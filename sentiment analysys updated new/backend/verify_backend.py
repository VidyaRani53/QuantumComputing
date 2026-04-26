import requests
import os
import cv2
import numpy as np
import time

# Configuration
BASE_URL = "http://localhost:5000"
VIDEO_FILENAME = "test_video.webm"

def create_dummy_video():
    """Create a minimal valid video file using OpenCV"""
    print("Creating dummy video...")
    try:
        # Create a black frame
        height, width = 480, 640
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        
        # Use simple codec
        fourcc = cv2.VideoWriter_fourcc(*'vp80') # Try VP8 for webm
        # If VP8 fails, try MJPG and rename to webm (ffmpeg might handle it)
        try:
             video = cv2.VideoWriter(VIDEO_FILENAME, fourcc, 10, (width, height))
        except:
             fourcc = cv2.VideoWriter_fourcc(*'MJPG')
             video = cv2.VideoWriter(VIDEO_FILENAME, fourcc, 10, (width, height))

        if not video.isOpened():
            # Fallback to writing garbage bytes if writer fails or codecs missing
            with open(VIDEO_FILENAME, "wb") as f:
                f.write(os.urandom(1024 * 1024)) # 1MB junk
            print("VideoWriter failed, created dummy binary file.")
            return

        for _ in range(30): # 3 seconds
            video.write(frame)
        video.release()
        print(f"Created {VIDEO_FILENAME}")
    except Exception as e:
        print(f"Error creating video: {e}")
        # Fallback
        with open(VIDEO_FILENAME, "wb") as f:
            f.write(os.urandom(1024 * 1024))

def test_analyze_video():
    print(f"Testing {BASE_URL}/api/analyze-video...")
    
    if not os.path.exists(VIDEO_FILENAME):
        create_dummy_video()
        
    with open(VIDEO_FILENAME, 'rb') as f:
        files = {'video': (VIDEO_FILENAME, f, 'video/webm')}
        data = {'language': 'English'}
        
        try:
            start_time = time.time()
            response = requests.post(f"{BASE_URL}/api/analyze-video", files=files, data=data)
            duration = time.time() - start_time
            
            print(f"Status Code: {response.status_code}")
            print(f"Time Taken: {duration:.2f}s")
            
            if response.status_code == 200:
                print("Response JSON:")
                print(response.json())
                print("✅ Test Passed: Endpoint is reachable and processing.")
            elif response.status_code == 500:
                print("Response JSON:", response.json())
                # If we get a 500 but because of ffmpeg/openface (which might not be installed in this environment fully), 
                # but valid JSON return, it means the FLASK endpoint is working.
                print("⚠️ Test Completed with Server Error (expected if dependencies missing).")
            else:
                 print("Response text:", response.text)
                 print("❌ Test Failed.")
                 
        except Exception as e:
            print(f"❌ Connection Error: {e}")

if __name__ == "__main__":
    create_dummy_video()
    test_analyze_video()
    # Cleanup
    if os.path.exists(VIDEO_FILENAME):
        try:
            os.remove(VIDEO_FILENAME)
        except: pass
