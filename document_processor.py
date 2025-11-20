"""
Google Generative AI Document Processing Example

This script demonstrates how to use the Google Generative AI SDK to process
and understand documents (PDFs) using the Gemini API with file management.

Reference: https://ai.google.dev/gemini-api/docs/document-processing#large-pdfs-urls
"""

from google import genai
from google.genai import types
import io
import httpx
import os
import re
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def convert_google_drive_url(url: str) -> str:
    """
    Convert Google Drive sharing URL to direct download URL.
    
    Args:
        url: Google Drive sharing URL (e.g., https://drive.google.com/file/d/FILE_ID/view)
    
    Returns:
        str: Direct download URL
    """
    # Extract file ID from various Google Drive URL formats
    patterns = [
        r'drive\.google\.com/file/d/([a-zA-Z0-9_-]+)',
        r'drive\.google\.com/open\?id=([a-zA-Z0-9_-]+)',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            file_id = match.group(1)
            return f"https://drive.google.com/uc?export=download&id={file_id}"
    
    # If no pattern matches, assume it's already a direct URL
    return url


# MIME type mapping for supported file formats
MIME_TYPE_MAP = {
    # Documents
    '.pdf': 'application/pdf',
    '.txt': 'text/plain',
    '.html': 'text/html',
    '.htm': 'text/html',
    '.md': 'text/markdown',
    '.csv': 'text/csv',
    
    # Microsoft Office
    '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
    '.doc': 'application/msword',
    '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    '.xls': 'application/vnd.ms-excel',
    '.pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
    '.ppt': 'application/vnd.ms-powerpoint',
    
    # Other formats
    '.xml': 'application/xml',
    '.json': 'application/json',
    '.rtf': 'application/rtf',
}

# Reverse mapping for content-type to extension
CONTENT_TYPE_TO_EXT = {
    'application/pdf': '.pdf',
    'text/plain': '.txt',
    'text/html': '.html',
    'text/markdown': '.md',
    'text/csv': '.csv',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document': '.docx',
    'application/msword': '.doc',
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': '.xlsx',
    'application/vnd.ms-excel': '.xls',
    'application/vnd.openxmlformats-officedocument.presentationml.presentation': '.pptx',
    'application/vnd.ms-powerpoint': '.ppt',
    'application/xml': '.xml',
    'application/json': '.json',
    'application/rtf': '.rtf',
    'application/octet-stream': '.pdf',  # Default for binary files (often PDFs from Google Drive)
}


def detect_file_type(url: str, content_type: str = None) -> tuple:
    """
    Detect file type from URL and content type.
    
    Args:
        url: The URL of the file
        content_type: Optional HTTP Content-Type header
    
    Returns:
        tuple: (file_extension, mime_type)
    """
    # First, try to get extension from URL
    url_lower = url.lower()
    for ext, mime in MIME_TYPE_MAP.items():
        if url_lower.endswith(ext) or f'{ext}?' in url_lower or f'{ext}#' in url_lower:
            return (ext, mime)
    
    # If no extension in URL, try content-type header
    if content_type:
        # Clean up content-type (remove charset, etc.)
        content_type_clean = content_type.split(';')[0].strip().lower()
        
        # Check if we have a mapping for this content type
        if content_type_clean in CONTENT_TYPE_TO_EXT:
            ext = CONTENT_TYPE_TO_EXT[content_type_clean]
            return (ext, MIME_TYPE_MAP.get(ext, content_type_clean))
    
    # Default to PDF if we can't determine
    print(f"⚠️  Could not determine file type from URL or Content-Type, defaulting to PDF")
    return ('.pdf', 'application/pdf')


def get_file_metadata(client: genai.Client, file_name: str):
    """
    Get metadata for an uploaded file.
    
    Args:
        client: Google Generative AI client
        file_name: Name of the uploaded file
    
    Returns:
        File metadata object
    """
    myfile = client.files.get(name=file_name)
    return myfile


def list_uploaded_files(client: genai.Client):
    """
    List all uploaded files.
    
    Args:
        client: Google Generative AI client
    
    Returns:
        List of uploaded files
    """
    files = client.files.list()
    return list(files)


def delete_file(client: genai.Client, file_name: str):
    """
    Delete an uploaded file.
    
    Args:
        client: Google Generative AI client
        file_name: Name of the file to delete
    """
    client.files.delete(name=file_name)
    print(f"Deleted file: {file_name}")


def process_document_from_url(url: str, prompt: str, api_key: str = None, cleanup: bool = True):
    """
    Process a document from a URL using Google Generative AI.
    Supports multiple file formats: PDF, DOCX, HTML, TXT, MD, CSV, and more.
    
    Args:
        url: URL to the document (supports Google Drive URLs and any direct file URL)
        prompt: The prompt/question to ask about the document
        api_key: Google API key (if not set, will use GOOGLE_API_KEY env var)
        cleanup: Whether to delete the uploaded file after processing
    
    Returns:
        tuple: (response_text, file_name) - The generated response and uploaded file name
    """
    # Initialize the client
    if api_key:
        client = genai.Client(api_key=api_key)
    else:
        # Will use GOOGLE_API_KEY environment variable
        client = genai.Client()
    
    # Convert Google Drive URL if needed
    download_url = convert_google_drive_url(url)
    print(f"Downloading document from: {download_url}")
    
    # Download the file with proper redirects
    response = httpx.get(download_url, follow_redirects=True)
    
    # Detect file type from URL and Content-Type header
    content_type = response.headers.get('content-type', '')
    file_ext, mime_type = detect_file_type(download_url, content_type)
    
    print(f"Detected file type: {file_ext} (MIME: {mime_type})")
    print(f"File size: {len(response.content):,} bytes")
    
    # Save to a temporary file with correct extension
    import tempfile
    with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as temp_file:
        temp_file.write(response.content)
        temp_path = temp_file.name
    
    try:
        print("Uploading document to Google AI...")
        sample_doc = client.files.upload(
            file=temp_path,
            config=dict(mime_type=mime_type)
        )
        
        file_name = sample_doc.name
        print(f"Document uploaded successfully.")
        print(f"  File Name: {file_name}")
        print(f"  File URI: {sample_doc.uri}")
        
        # Get and display file metadata
        file_metadata = get_file_metadata(client, file_name)
        print(f"  File Size: {file_metadata.size_bytes} bytes")
        print(f"  MIME Type: {file_metadata.mime_type}")
        
        print(f"\nProcessing with prompt: '{prompt}'")
        
        # Generate content using the document
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[prompt, sample_doc]
        )
        
        # Cleanup if requested
        if cleanup:
            print(f"\nCleaning up uploaded file...")
            delete_file(client, file_name)
        
        return response.text, file_name
    
    finally:
        # Clean up temporary file
        if os.path.exists(temp_path):
            os.unlink(temp_path)


def process_local_document(file_path: str, prompt: str, api_key: str = None, cleanup: bool = True):
    """
    Process a local document file using Google Generative AI.
    Supports multiple file formats: PDF, DOCX, HTML, TXT, MD, CSV, and more.
    
    Args:
        file_path: Path to the local document file
        prompt: The prompt/question to ask about the document
        api_key: Google API key (if not set, will use GOOGLE_API_KEY env var)
        cleanup: Whether to delete the uploaded file after processing
    
    Returns:
        tuple: (response_text, file_name) - The generated response and uploaded file name
    """
    # Initialize the client
    if api_key:
        client = genai.Client(api_key=api_key)
    else:
        client = genai.Client()
    
    # Detect file type from file extension
    file_ext, mime_type = detect_file_type(file_path)
    
    print(f"Uploading local document: {file_path}")
    print(f"Detected file type: {file_ext} (MIME: {mime_type})")
    
    # Upload the local file
    sample_doc = client.files.upload(
        file=file_path,
        config=dict(mime_type=mime_type)
    )
    
    file_name = sample_doc.name
    print(f"Document uploaded successfully.")
    print(f"  File Name: {file_name}")
    print(f"  File URI: {sample_doc.uri}")
    
    # Get and display file metadata
    file_metadata = get_file_metadata(client, file_name)
    print(f"  File Size: {file_metadata.size_bytes} bytes")
    print(f"  MIME Type: {file_metadata.mime_type}")
    
    print(f"\nProcessing with prompt: '{prompt}'")
    
    # Generate content using the document
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[prompt, sample_doc]
    )
    
    # Cleanup if requested
    if cleanup:
        print(f"\nCleaning up uploaded file...")
        delete_file(client, file_name)
    
    return response.text, file_name


def list_all_files(api_key: str = None):
    """
    List all uploaded files in your Google AI account.
    
    Args:
        api_key: Google API key (if not set, will use GOOGLE_API_KEY env var)
    """
    # Initialize the client
    if api_key:
        client = genai.Client(api_key=api_key)
    else:
        client = genai.Client()
    
    print("Listing all uploaded files:")
    files = list_uploaded_files(client)
    
    if not files:
        print("  No files found.")
    else:
        for i, file in enumerate(files, 1):
            print(f"\n{i}. {file.name}")
            print(f"   URI: {file.uri}")
            print(f"   Size: {file.size_bytes} bytes")
            print(f"   MIME Type: {file.mime_type}")
            print(f"   Created: {file.create_time}")


if __name__ == "__main__":
    # Example usage with various URL sources
    # Make sure to set your GOOGLE_API_KEY environment variable
    # export GOOGLE_API_KEY="your-api-key-here"
    
    print("="*70)
    print("MULTI-SOURCE DOCUMENT PROCESSING")
    print("="*70)
    print("\nThis script supports documents from ANY URL source:")
    print("  • Google Drive")
    print("  • AWS S3 buckets")
    print("  • Custom websites")
    print("  • GitHub repositories")
    print("  • Direct file URLs")
    print("="*70)
    
    # Example URLs from different sources
    # Uncomment and use the one you want to test
    
    # Example 1: S3 URL (your example)
    s3_url = "https://s3content.apdigital.net/ap-intelligence/Google_Agent_by_Kaggle_Tranning/Agent%20Quality.pdf"
    
    # Example 2: Google Drive URL (auto-converted)
    # google_drive_url = "https://drive.google.com/file/d/1EnTSGztSrjooYMLaDe8EnoATfsSoe3xv/view"
    
    # Example 3: GitHub raw content
    # github_url = "https://raw.githubusercontent.com/username/repo/main/document.pdf"
    
    # Example 4: Direct website URL
    # website_url = "https://example.com/files/document.pdf"
    
    # Example 5: Any other direct URL
    # custom_url = "https://your-domain.com/path/to/file.docx"
    
    # Choose which URL to process
    url_to_process = s3_url
    prompt = "Summarize this document in Thai Language with adding emoji"
    
    try:
        print(f"\nProcessing document from: {url_to_process[:60]}...")
        print("="*70)
        
        result, file_name = process_document_from_url(
            url_to_process, 
            prompt,
            cleanup=True  # Automatically delete after processing
        )
        
        print("\n" + "="*70)
        print("RESPONSE:")
        print("="*70)
        print(result)
        
        # Optional: List all remaining files
        print("\n" + "="*70)
        print("CHECKING REMAINING FILES:")
        print("="*70)
        list_all_files()
        
    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure to:")
        print("1. Set GOOGLE_API_KEY environment variable")
        print("2. Provide a valid URL to a document")
        print("3. Have an active internet connection")
        print("4. Ensure the file is publicly accessible")
        print("\nSupported formats:")
        print("  PDF, DOCX, XLSX, PPTX, HTML, TXT, MD, CSV, XML, JSON, RTF")
