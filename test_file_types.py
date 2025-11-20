"""
Test script for multi-format file type detection
"""

from document_processor import detect_file_type, MIME_TYPE_MAP


def test_file_type_detection():
    """Test file type detection from various URLs and content types."""
    
    print("="*70)
    print("TESTING FILE TYPE DETECTION")
    print("="*70)
    
    test_cases = [
        # (url, content_type, expected_ext, expected_mime)
        ("https://example.com/document.pdf", None, ".pdf", "application/pdf"),
        ("https://example.com/file.docx", None, ".docx", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
        ("https://example.com/page.html", None, ".html", "text/html"),
        ("https://example.com/data.txt", None, ".txt", "text/plain"),
        ("https://example.com/readme.md", None, ".md", "text/markdown"),
        ("https://example.com/data.csv", None, ".csv", "text/csv"),
        ("https://example.com/file.xlsx", None, ".xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"),
        ("https://example.com/presentation.pptx", None, ".pptx", "application/vnd.openxmlformats-officedocument.presentationml.presentation"),
        
        # URLs with query parameters
        ("https://example.com/file.pdf?download=true", None, ".pdf", "application/pdf"),
        ("https://example.com/doc.docx#section1", None, ".docx", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
        
        # Content-Type based detection (no extension in URL)
        ("https://example.com/download/12345", "application/pdf", ".pdf", "application/pdf"),
        ("https://example.com/file", "text/plain; charset=utf-8", ".txt", "text/plain"),
        ("https://example.com/doc", "application/vnd.openxmlformats-officedocument.wordprocessingml.document", ".docx", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
    ]
    
    passed = 0
    failed = 0
    
    for i, (url, content_type, expected_ext, expected_mime) in enumerate(test_cases, 1):
        ext, mime = detect_file_type(url, content_type)
        
        status = "✅ PASS" if (ext == expected_ext and mime == expected_mime) else "❌ FAIL"
        if ext == expected_ext and mime == expected_mime:
            passed += 1
        else:
            failed += 1
        
        print(f"\nTest {i}: {status}")
        print(f"  URL: {url}")
        if content_type:
            print(f"  Content-Type: {content_type}")
        print(f"  Expected: {expected_ext} | {expected_mime}")
        print(f"  Got:      {ext} | {mime}")
    
    print("\n" + "="*70)
    print(f"RESULTS: {passed} passed, {failed} failed out of {len(test_cases)} tests")
    print("="*70)
    
    return failed == 0


def show_supported_formats():
    """Display all supported file formats."""
    print("\n" + "="*70)
    print("SUPPORTED FILE FORMATS")
    print("="*70)
    
    print("\n📄 Document Formats:")
    doc_formats = {k: v for k, v in MIME_TYPE_MAP.items() if k in ['.pdf', '.txt', '.md', '.rtf', '.csv']}
    for ext, mime in doc_formats.items():
        print(f"  {ext:8} → {mime}")
    
    print("\n📊 Microsoft Office Formats:")
    office_formats = {k: v for k, v in MIME_TYPE_MAP.items() if k in ['.docx', '.doc', '.xlsx', '.xls', '.pptx', '.ppt']}
    for ext, mime in office_formats.items():
        print(f"  {ext:8} → {mime}")
    
    print("\n🌐 Web Formats:")
    web_formats = {k: v for k, v in MIME_TYPE_MAP.items() if k in ['.html', '.htm', '.xml', '.json']}
    for ext, mime in web_formats.items():
        print(f"  {ext:8} → {mime}")
    
    print("\n" + "="*70)


if __name__ == "__main__":
    # Run tests
    all_passed = test_file_type_detection()
    
    # Show supported formats
    show_supported_formats()
    
    if all_passed:
        print("\n✅ All tests passed!")
        print("\nThe document processor now supports multiple file formats from any URL:")
        print("  • PDF, DOCX, XLSX, PPTX (Microsoft Office)")
        print("  • HTML, TXT, MD, CSV (Text formats)")
        print("  • XML, JSON, RTF (Other formats)")
        print("\nTry it with:")
        print("  python3 document_processor.py")
    else:
        print("\n⚠️  Some tests failed. Please review the output above.")
