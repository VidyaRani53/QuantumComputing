"""
Generate a valid WebM video for testing and send it to the endpoint.
"""
import subprocess
import requests
import os

def create_dummy_video(filename="dummy_test.webm"):
    # Generate 2 seconds of video (black color) with silent audio using ffmpeg
    cmd = [
        'ffmpeg',
        '-f', 'lavfi', '-i', 'color=c=black:s=640x480:d=2',
        '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono',
        '-c:v', 'libvpx', '-c:a', 'libvorbis',
        '-shortest',
        '-y',
        filename
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return filename

print("Generating valid test video...")
try:
    video_file = create_dummy_video()
    print(f"✓ Created {video_file} ({os.path.getsize(video_file)} bytes)")
except Exception as e:
    print(f"✗ Failed to create video: {e}")
    exit(1)

print("\nTesting /api/analyze-video endpoint with VALID video...")
print("="*60)

try:
    with open(video_file, 'rb') as f:
        files = {'video': ('recording.webm', f, 'video/webm')}
        data = {'language': 'English'}
        
        response = requests.post(
            'http://localhost:5000/api/analyze-video',
            files=files,
            data=data,
            timeout=30  # Give it time to process
        )
    
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {response.json()}")
    except:
        print(f"Response Text: {response.text[:500]}")
    
    if response.status_code == 200:
        print("\n✓ SUCCESS! The endpoint works for valid videos.")
    else:
        print("\n✗ FAILURE! The endpoint failed even for a valid video.")

except Exception as e:
    print(f"✗ Request failed: {e}")

# Cleanup
if os.path.exists(video_file):
    os.remove(video_file)
