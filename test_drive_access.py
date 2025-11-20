"""
Quick test to check if the Google Drive file is accessible
"""

import httpx

# Your Google Drive URL
google_drive_url = "https://drive.google.com/file/d/1EnTSGztSrjooYMLaDe8EnoATfsSoe3xv/view"

# Convert to direct download
file_id = "1EnTSGztSrjooYMLaDe8EnoATfsSoe3xv"
direct_url = f"https://drive.google.com/uc?export=download&id={file_id}"

print(f"Testing Google Drive file access...")
print(f"File ID: {file_id}")
print(f"Direct URL: {direct_url}")
print()

try:
    response = httpx.get(direct_url, follow_redirects=True)
    print(f"Status Code: {response.status_code}")
    print(f"Content Type: {response.headers.get('content-type', 'unknown')}")
    print(f"Content Length: {len(response.content)} bytes")
    
    # Check if it's HTML (usually means access denied or login required)
    if 'text/html' in response.headers.get('content-type', ''):
        print("\n⚠️  WARNING: Received HTML instead of PDF")
        print("This usually means:")
        print("  1. The file is not publicly accessible")
        print("  2. The file requires Google login")
        print("  3. The file ID is incorrect")
        print("\nTo fix:")
        print("  1. Open the file in Google Drive")
        print("  2. Click 'Share' button")
        print("  3. Change to 'Anyone with the link' can view")
        print("  4. Make sure it's set to 'Viewer' permission")
    elif 'application/pdf' in response.headers.get('content-type', ''):
        print("\n✅ SUCCESS: PDF file is accessible!")
        print(f"   File size: {len(response.content)} bytes")
    else:
        print(f"\n⚠️  Unexpected content type: {response.headers.get('content-type')}")
        
except Exception as e:
    print(f"\n❌ ERROR: {e}")
