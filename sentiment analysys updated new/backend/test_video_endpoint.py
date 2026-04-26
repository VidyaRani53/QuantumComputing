"""
Test the video analysis endpoint with a minimal request
"""
import requests
import io

print("Testing /api/analyze-video endpoint...")
print("="*60)

# Create a minimal fake video blob (just some bytes)
fake_video = io.BytesIO(b"fake video content for testing")
fake_video.name = "test.webm"

files = {'video': ('test.webm', fake_video, 'video/webm')}
data = {'language': 'English'}

try:
    response = requests.post(
        'http://localhost:5000/api/analyze-video',
        files=files,
        data=data,
        timeout=5
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print(f"\nResponse Body:")
    print(response.text[:500])  # First 500 chars
    
    if response.status_code == 200:
        print("\n✓ Endpoint is accessible!")
    else:
        print(f"\n✗ Endpoint returned error {response.status_code}")
        
except requests.exceptions.ConnectionError:
    print("✗ Could not connect to backend on port 5000")
    print("Please make sure 'python app.py' is running")
except Exception as e:
    print(f"✗ Error: {e}")

print("="*60)
