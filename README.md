# Google Generative AI Document Processing

This project demonstrates how to use the Google Generative AI SDK to process and understand documents in **multiple formats** using the Gemini API with automatic file management and cleanup.

## Features

✨ **Process documents from URLs or local files**  
🔄 **Automatic Google Drive URL conversion**  
📄 **Multi-format support**: PDF, DOCX, XLSX, PPTX, HTML, TXT, MD, CSV, and more  
🔍 **Automatic file type detection** from URLs and Content-Type headers  
📊 **File metadata retrieval**  
📋 **List all uploaded files**  
🗑️ **Automatic cleanup after processing**  
🎯 **Uses latest `gemini-2.5-flash` model**  
⚙️ **Auto-loads API key from `.env` file**

## Supported File Formats

| Category | Formats | Extensions |
|----------|---------|------------|
| **Documents** | PDF, Text, Markdown, CSV, RTF | `.pdf`, `.txt`, `.md`, `.csv`, `.rtf` |
| **Microsoft Office** | Word, Excel, PowerPoint | `.docx`, `.doc`, `.xlsx`, `.xls`, `.pptx`, `.ppt` |
| **Web** | HTML, XML, JSON | `.html`, `.htm`, `.xml`, `.json` |

## Setup

### 1. Activate Virtual Environment

```bash
source .venv/bin/activate
```

### 2. Set Up API Key

Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey) and set it as an environment variable:

```bash
export GOOGLE_API_KEY="your-api-key-here"
```

Alternatively, create a `.env` file (copy from `.env.example`):

```bash
cp .env.example .env
# Edit .env and add your API key
```

## Usage

### Process Documents from Any URL Source

The processor works with **any publicly accessible URL**, including:
- 🌐 **AWS S3 buckets**
- 📁 **Google Drive** (auto-converts sharing links)
- 🐙 **GitHub repositories** (raw content)
- 🌍 **Custom websites**
- 📂 **Direct file URLs**

```python
from document_processor import process_document_from_url

# AWS S3 URL
s3_result, _ = process_document_from_url(
    "https://s3content.apdigital.net/path/to/document.pdf",
    "Summarize this document"
)

# Google Drive URL (automatically converted)
drive_result, _ = process_document_from_url(
    "https://drive.google.com/file/d/FILE_ID/view",
    "What are the main points?"
)

# GitHub raw content
github_result, _ = process_document_from_url(
    "https://raw.githubusercontent.com/user/repo/main/README.md",
    "Summarize this README"
)

# Custom website
website_result, _ = process_document_from_url(
    "https://example.com/files/report.docx",
    "What are the key findings?"
)

# Any direct URL
result, _ = process_document_from_url(
    "https://your-domain.com/document.pdf",
    "Analyze this document",
    cleanup=True  # Auto-delete after processing
)
```

### Process Different File Formats

The processor **automatically detects** file types and handles them appropriately:

```python
from document_processor import process_document_from_url

# PDF file
pdf_result, _ = process_document_from_url(
    "https://example.com/document.pdf",
    "Summarize this PDF"
)

# Word document
docx_result, _ = process_document_from_url(
    "https://example.com/report.docx",
    "What are the main points?"
)

# HTML webpage
html_result, _ = process_document_from_url(
    "https://example.com/article.html",
    "Summarize this webpage"
)

# Text file
txt_result, _ = process_document_from_url(
    "https://example.com/readme.txt",
    "What is this about?"
)

# Markdown file
md_result, _ = process_document_from_url(
    "https://raw.githubusercontent.com/user/repo/main/README.md",
    "Summarize this README"
)
```

### Process a Local Document

```python
from document_processor import process_local_document

file_path = "path/to/your/document.pdf"
prompt = "What are the main topics covered in this document?"

result, file_name = process_local_document(file_path, prompt, cleanup=True)
print(result)
```

### File Management Functions

#### Get File Metadata

```python
from google import genai
from document_processor import get_file_metadata

client = genai.Client()
file_metadata = get_file_metadata(client, "files/abc123")
print(f"Size: {file_metadata.size_bytes} bytes")
print(f"MIME Type: {file_metadata.mime_type}")
```

#### List All Uploaded Files

```python
from document_processor import list_all_files

# Lists all files with details
list_all_files()
```

#### Delete a File

```python
from google import genai
from document_processor import delete_file

client = genai.Client()
delete_file(client, "files/abc123")
```

### Run the Example Script

The script includes a complete example using the Google Drive URL:

```bash
python document_processor.py
```

This will:
1. Download the document from Google Drive
2. Upload it to Google AI
3. Display file metadata
4. Process it with the prompt "Summarize this document"
5. Show the AI response
6. **Automatically delete the uploaded file** (cleanup)
7. List any remaining files

## Important Notes

### URL Sources

The script works with **any publicly accessible URL**:

**Supported Sources:**
- AWS S3 buckets
- Google Drive (auto-converts sharing links)
- GitHub repositories
- Custom websites
- Direct file URLs

**Google Drive URLs:**
- Sharing links are **automatically converted** to direct download URLs
- Format: `https://drive.google.com/file/d/FILE_ID/view` → Auto-converted
- No manual conversion needed!

**File Access Requirements:**
- Files must be **publicly accessible** (no authentication required)
- For Google Drive: Set to "Anyone with the link can view"
- For S3: Ensure bucket/object has public read permissions
- For custom URLs: File must be downloadable without login

### Automatic Cleanup

By default, uploaded files are **automatically deleted** after processing to avoid cluttering your Google AI storage:

```python
# Cleanup enabled (default)
result, file_name = process_document_from_url(url, prompt, cleanup=True)

# Keep the file (disable cleanup)
result, file_name = process_document_from_url(url, prompt, cleanup=False)
```

### Supported Models

The script uses `gemini-2.5-flash` by default. You can modify the model in the code:
- `gemini-2.5-flash` (default - latest and fastest)
- `gemini-1.5-flash`
- `gemini-1.5-pro`

### File Access Requirements

For Google Drive files:
- File must be **publicly accessible** (anyone with the link can view)
- Or you need appropriate permissions

## API Reference

### `process_document_from_url(url, prompt, api_key=None, cleanup=True)`
Process a document from a URL.

**Parameters:**
- `url` (str): URL to PDF (supports Google Drive URLs)
- `prompt` (str): Question/instruction for the AI
- `api_key` (str, optional): API key (uses env var if not provided)
- `cleanup` (bool): Delete file after processing (default: True)

**Returns:** `(response_text, file_name)` tuple

### `process_local_document(file_path, prompt, api_key=None, cleanup=True)`
Process a local PDF file.

**Parameters:**
- `file_path` (str): Path to local PDF
- `prompt` (str): Question/instruction for the AI
- `api_key` (str, optional): API key (uses env var if not provided)
- `cleanup` (bool): Delete file after processing (default: True)

**Returns:** `(response_text, file_name)` tuple

### `list_all_files(api_key=None)`
List all uploaded files in your Google AI account.

### `get_file_metadata(client, file_name)`
Get metadata for a specific uploaded file.

### `delete_file(client, file_name)`
Delete a specific uploaded file.

### `convert_google_drive_url(url)`
Convert Google Drive sharing URL to direct download URL.

## Reference

- [Google Gemini API - Document Processing](https://ai.google.dev/gemini-api/docs/document-processing#large-pdfs-urls)
- [Google AI Studio](https://aistudio.google.com/)

## Dependencies

- `google-genai` - Google Generative AI SDK
- `httpx` - HTTP client for downloading documents
- `python-dotenv` - Loads environment variables from `.env` file
