"""
Example script demonstrating multi-format document processing
"""

from document_processor import process_document_from_url
from dotenv import load_dotenv

load_dotenv()


def main():
    """
    Example usage with different file formats.
    Replace these URLs with your own test files.
    """
    
    print("="*70)
    print("MULTI-FORMAT DOCUMENT PROCESSING EXAMPLES")
    print("="*70)
    
    # Example 1: PDF from Google Drive (already working)
    print("\n" + "="*70)
    print("Example 1: PDF from Google Drive")
    print("="*70)
    pdf_url = "https://drive.google.com/file/d/1EnTSGztSrjooYMLaDe8EnoATfsSoe3xv/view"
    try:
        result, _ = process_document_from_url(pdf_url, "Summarize this document in 2 sentences")
        print(f"\nResponse: {result[:200]}...")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 2: Plain text file
    print("\n" + "="*70)
    print("Example 2: Text File (.txt)")
    print("="*70)
    print("To test with a .txt file, provide a URL like:")
    print("  https://raw.githubusercontent.com/user/repo/main/README.txt")
    # Uncomment and replace with actual URL:
    # txt_url = "https://example.com/file.txt"
    # result, _ = process_document_from_url(txt_url, "What is this text about?")
    # print(f"\nResponse: {result}")
    
    # Example 3: HTML webpage
    print("\n" + "="*70)
    print("Example 3: HTML Webpage")
    print("="*70)
    print("To test with HTML, provide a URL like:")
    print("  https://example.com/page.html")
    # Uncomment and replace with actual URL:
    # html_url = "https://example.com/article.html"
    # result, _ = process_document_from_url(html_url, "Summarize this webpage")
    # print(f"\nResponse: {result}")
    
    # Example 4: DOCX file
    print("\n" + "="*70)
    print("Example 4: Word Document (.docx)")
    print("="*70)
    print("To test with a .docx file, provide a URL like:")
    print("  https://example.com/document.docx")
    # Uncomment and replace with actual URL:
    # docx_url = "https://example.com/report.docx"
    # result, _ = process_document_from_url(docx_url, "What are the main points?")
    # print(f"\nResponse: {result}")
    
    # Example 5: Markdown file
    print("\n" + "="*70)
    print("Example 5: Markdown File (.md)")
    print("="*70)
    print("To test with a .md file, provide a URL like:")
    print("  https://raw.githubusercontent.com/user/repo/main/README.md")
    # Uncomment and replace with actual URL:
    # md_url = "https://raw.githubusercontent.com/user/repo/main/README.md"
    # result, _ = process_document_from_url(md_url, "Summarize this README")
    # print(f"\nResponse: {result}")
    
    print("\n" + "="*70)
    print("SUPPORTED FORMATS")
    print("="*70)
    print("✅ PDF (.pdf)")
    print("✅ Word (.docx, .doc)")
    print("✅ Excel (.xlsx, .xls)")
    print("✅ PowerPoint (.pptx, .ppt)")
    print("✅ Text (.txt)")
    print("✅ HTML (.html, .htm)")
    print("✅ Markdown (.md)")
    print("✅ CSV (.csv)")
    print("✅ XML (.xml)")
    print("✅ JSON (.json)")
    print("✅ RTF (.rtf)")
    
    print("\n" + "="*70)
    print("HOW TO USE")
    print("="*70)
    print("1. Replace the example URLs above with your own file URLs")
    print("2. Uncomment the code for the format you want to test")
    print("3. Run: python3 examples_multi_format.py")
    print("\nThe script will automatically:")
    print("  • Detect the file type from the URL")
    print("  • Download and upload with correct MIME type")
    print("  • Process with Gemini AI")
    print("  • Clean up uploaded files")


if __name__ == "__main__":
    main()
