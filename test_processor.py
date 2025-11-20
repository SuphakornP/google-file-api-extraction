"""
Test script to verify the document processor functions work correctly.
This tests the utility functions without making actual API calls.
"""

from document_processor import convert_google_drive_url


def test_google_drive_url_conversion():
    """Test Google Drive URL conversion."""
    print("Testing Google Drive URL conversion...")
    
    # Test case 1: Standard sharing link
    url1 = "https://drive.google.com/file/d/1EnTSGztSrjooYMLaDe8EnoATfsSoe3xv/view"
    expected1 = "https://drive.google.com/uc?export=download&id=1EnTSGztSrjooYMLaDe8EnoATfsSoe3xv"
    result1 = convert_google_drive_url(url1)
    
    print(f"\nTest 1: Standard sharing link")
    print(f"  Input:    {url1}")
    print(f"  Expected: {expected1}")
    print(f"  Result:   {result1}")
    print(f"  Status:   {'✅ PASS' if result1 == expected1 else '❌ FAIL'}")
    
    # Test case 2: Open link format
    url2 = "https://drive.google.com/open?id=1EnTSGztSrjooYMLaDe8EnoATfsSoe3xv"
    expected2 = "https://drive.google.com/uc?export=download&id=1EnTSGztSrjooYMLaDe8EnoATfsSoe3xv"
    result2 = convert_google_drive_url(url2)
    
    print(f"\nTest 2: Open link format")
    print(f"  Input:    {url2}")
    print(f"  Expected: {expected2}")
    print(f"  Result:   {result2}")
    print(f"  Status:   {'✅ PASS' if result2 == expected2 else '❌ FAIL'}")
    
    # Test case 3: Already direct download URL
    url3 = "https://example.com/document.pdf"
    expected3 = "https://example.com/document.pdf"
    result3 = convert_google_drive_url(url3)
    
    print(f"\nTest 3: Non-Google Drive URL (should pass through)")
    print(f"  Input:    {url3}")
    print(f"  Expected: {expected3}")
    print(f"  Result:   {result3}")
    print(f"  Status:   {'✅ PASS' if result3 == expected3 else '❌ FAIL'}")
    
    print("\n" + "="*70)
    print("All utility function tests completed!")
    print("="*70)


if __name__ == "__main__":
    test_google_drive_url_conversion()
    
    print("\n" + "="*70)
    print("NEXT STEPS:")
    print("="*70)
    print("1. Set your GOOGLE_API_KEY environment variable")
    print("   export GOOGLE_API_KEY='your-api-key-here'")
    print("\n2. Run the main script to test with actual API:")
    print("   python document_processor.py")
    print("\nThe script will:")
    print("  • Download and process the Google Drive document")
    print("  • Show file metadata")
    print("  • Display the AI response")
    print("  • Automatically clean up the uploaded file")
    print("  • List any remaining files")
