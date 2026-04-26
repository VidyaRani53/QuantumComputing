import cv2
import numpy as np
import os
import sys

# Add current directory to path so we can import video_processor
sys.path.append(os.getcwd())
from video_processor import VideoProcessor

def create_dummy_video(filename='test_face.mp4'):
    """Creates a dummy video with a drawing that looks like a face to trigger detection"""
    width, height = 640, 480
    fps = 30
    seconds = 2
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(filename, fourcc, fps, (width, height))
    
    # Draw a simple face: Circle for face, two circles for eyes, ellipse for mouth
    for i in range(fps * seconds):
        frame = np.full((height, width, 3), 255, dtype=np.uint8)
        
        # Face
        cv2.circle(frame, (320, 240), 100, (0, 0, 0), 2)
        # Left Eye
        cv2.circle(frame, (280, 200), 10, (0, 0, 0), -1)
        # Right Eye
        cv2.circle(frame, (360, 200), 10, (0, 0, 0), -1)
        # Mouth (Smile)
        cv2.ellipse(frame, (320, 280), (40, 20), 0, 0, 180, (0, 0, 0), 2)
        
        out.write(frame)
    
    out.release()
    print(f"Created {filename}")
    return filename

def test_mediapipe():
    print("Testing MediaPipe Integration...")
    vp = VideoProcessor()
    # Mock temp_dir since we aren't calling process_video
    vp.temp_dir = os.getcwd() 
    
    video_path = create_dummy_video()
    
    try:
        print("Running analysis...")
        # Direct call to the method we modified
        # Note: In the file it is called _fallback_facial_analysis but logic is now MediaPipe
        result = vp._fallback_facial_analysis(video_path)
        print("\n--- Result ---")
        print(result)
        
        if "Facial analysis error" in result or "unavailable" in result:
             print("\n❌ FAILED")
        else:
             print("\n✅ SUCCESS")
             
    except Exception as e:
        print(f"\n❌ EXCEPTION: {e}")
    finally:
        if os.path.exists(video_path):
            os.remove(video_path)
            
if __name__ == "__main__":
    test_mediapipe()
