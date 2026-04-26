"""
Video Emotion Analysis Module
Processes video files to extract facial emotions and speech content
Uses OpenFace 3.0 for facial analysis and FFmpeg for audio extraction
"""

import os
import subprocess
import tempfile
import shutil
import pandas as pd
import cv2
from pathlib import Path
import json

class VideoProcessor:
    """Handles video processing for emotion detection"""
    
    def __init__(self):
        self.temp_dir = None
        self.temp_files = []
        
    def process_video(self, video_path, language='English'):
        """
        Main processing pipeline for video emotion analysis
        """
        self._log("Process Video: Starting")
        try:
            # Create temporary directory
            self.temp_dir = tempfile.mkdtemp()
            self._log(f"Process Video: Temp dir created at {self.temp_dir}")
            
            # Extract audio from video
            self._log("Process Video: Extracting audio...")
            audio_path = self.extract_audio(video_path)
            self._log(f"Process Video: Audio extracted to {audio_path}")
            
            # Extract facial emotions
            self._log("Process Video: Facial analysis disabled by user request.")
            # facial_data = self.analyze_facial_emotions(video_path)
            facial_data = "Facial analysis disabled. Using audio/speech only."
            self._log(f"Process Video: Facial analysis complete (Placeholder).")
            
            # print("DEBUG: Processing complete. Audio: {audio_path}, Emotions: {facial_data}")
            
            return {
                'audio_path': audio_path,
                'facial_emotions': facial_data,
                'success': True
            }
            
        except Exception as e:
            self._log(f"Process Video: Error - {str(e)}")
            return {
                'audio_path': None,
                'facial_emotions': 'Not available',
                'success': False,
                'error': str(e)
            }

    def _log(self, message):
        try:
            log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "processor_debug.log")
            with open(log_path, "a") as f:
                f.write(f"{pd.Timestamp.now()}: {message}\n")
        except:
            pass
    
    def extract_audio(self, video_path):
        """
        Extract audio from video using FFmpeg
        
        Args:
            video_path: Path to input video
            
        Returns:
            str: Path to extracted audio file
        """
        audio_path = os.path.join(self.temp_dir, 'extracted_audio.wav')
        self.temp_files.append(audio_path)
        
        try:
            # FFmpeg command to extract audio
            cmd = [
                'ffmpeg',
                '-i', video_path,
                '-vn',  # No video
                '-acodec', 'pcm_s16le',  # PCM audio codec
                '-ar', '16000',  # Sample rate
                '-ac', '1',  # Mono
                '-y',  # Overwrite output
                audio_path
            ]
            
            result = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True
            )
            
            if os.path.exists(audio_path):
                return audio_path
            else:
                raise Exception("Audio extraction failed")
                
        except subprocess.CalledProcessError:
            # Return a generic error to avoid massive log dumps in the response
            raise Exception("Video processing failed: Invalid video format or file corruption.")
        except FileNotFoundError:
            raise Exception("FFmpeg not found. Please install FFmpeg and add to PATH")
    
    def analyze_facial_emotions(self, video_path):
        """
        Analyze facial emotions using OpenFace 3.0
        
        Args:
            video_path: Path to input video
            
        Returns:
            str: Human-readable facial emotion summary
        """
        try:
            # Check if OpenFace is available
            if not self._check_openface():
                # Fallback to OpenCV-based analysis
                return self._fallback_facial_analysis(video_path)
            
            # Run OpenFace FeatureExtraction
            output_dir = os.path.join(self.temp_dir, 'openface_output')
            os.makedirs(output_dir, exist_ok=True)
            
            cmd = [
                'FeatureExtraction',
                '-f', video_path,
                '-out_dir', output_dir,
                '-aus'  # Extract Action Units
            ]
            
            result = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=60  # 60 second timeout
            )
            
            # Find the output CSV file
            csv_files = list(Path(output_dir).glob('*.csv'))
            if not csv_files:
                return self._fallback_facial_analysis(video_path)
            
            # Parse OpenFace output
            au_data = pd.read_csv(csv_files[0])
            
            # Summarize facial emotions
            summary = self._summarize_facial_data(au_data)
            
            return summary
            
        except Exception as e:
            print(f"OpenFace analysis error: {e}")
            # Fallback to basic analysis
            return self._fallback_facial_analysis(video_path)
    
    def _check_openface(self):
        """Check if OpenFace is installed and available"""
        try:
            result = subprocess.run(
                ['FeatureExtraction', '-h'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=5
            )
            return True
        except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
            return False
    
    def _fallback_facial_analysis(self, video_path):
        """
        Advanced Facial Analysis using MediaPipe Face Mesh (Blendshapes)
        Analyzes 52 specific facial movements (Blendshapes) for granular emotion detection.
        """
        try:
            import mediapipe as mp
            from mediapipe.tasks import python
            from mediapipe.tasks.python import vision
            import urllib.request
            import numpy as np
        except ImportError:
             return "Facial analysis unavailable: 'mediapipe' library not installed."

        try:
            # 1. Ensure Model Exists (Persistent Storage)
            # Use 'models' directory in the backend folder
            base_dir = os.path.dirname(os.path.abspath(__file__))
            models_dir = os.path.join(base_dir, 'models')
            os.makedirs(models_dir, exist_ok=True)
            
            model_path = os.path.join(models_dir, 'face_landmarker.task')
            
            if not os.path.exists(model_path):
                 print(f"DEBUG: Downloading MediaPipe Face Landmarker model to {model_path}...")
                 url = "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task"
                 try:
                    urllib.request.urlretrieve(url, model_path)
                    print("DEBUG: Download complete.")
                 except Exception as e:
                    return f"Failed to download MediaPipe model: {str(e)}"
            
            # 2. Init Landmarker
            base_options = python.BaseOptions(model_asset_path=model_path)
            options = vision.FaceLandmarkerOptions(
                base_options=base_options,
                output_face_blendshapes=True,
                output_facial_transformation_matrixes=False,
                num_faces=1
            )
            detector = vision.FaceLandmarker.create_from_options(options)

            # 3. Process Video
            cap = cv2.VideoCapture(video_path)
            fps = cap.get(cv2.CAP_PROP_FPS) or 30
            frame_count = 0
            
            # Store blendshape history
            # Map of shape_name -> list of scores
            history = {} 
            
            # Sample rate: Every 2nd frame for high detail
            sample_rate = 2
            frames_analyzed = 0
            
            while cap.isOpened():
                ret, frame = cap.read()
                if not ret:
                    break
                
                if frame_count % sample_rate == 0:
                    # Convert to RGB for MediaPipe
                    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
                    
                    try:
                        detection_result = detector.detect(mp_image)
                        
                        if detection_result.face_blendshapes:
                            frames_analyzed += 1
                            # face_blendshapes is a list of lists (one per face)
                            # We only took 1 face
                            shapes = detection_result.face_blendshapes[0]
                            
                            for shape in shapes:
                                if shape.category_name not in history:
                                    history[shape.category_name] = []
                                history[shape.category_name].append(shape.score)
                    except Exception as e:
                        pass
                
                frame_count += 1
            cap.release()

            if frames_analyzed == 0:
                # Basic OpenCV fallback if MediaPipe fails to find faces
                return "No faces detected by high-precision analysis."

            # 4. Analyze Blendshapes
            # Calculate averages for meaningful shapes
            averages = {k: sum(v)/len(v) for k, v in history.items()}
            peaks = {k: max(v) for k, v in history.items()}
            
            signals = []
            
            # --- Detailed Mapping Logic ---
            
            # Eyes & Brows (Focus / Surprise / Concern)
            brow_down = (averages.get('browDownLeft', 0) + averages.get('browDownRight', 0)) / 2
            brow_up = (averages.get('browInnerUp', 0) + averages.get('browOuterUpLeft', 0) + averages.get('browOuterUpRight', 0)) / 3
            eye_squint = (averages.get('eyeSquintLeft', 0) + averages.get('eyeSquintRight', 0)) / 2
            eye_wide = (averages.get('eyeWideLeft', 0) + averages.get('eyeWideRight', 0)) / 2
            
            if brow_down > 0.4:
                signals.append("Brows lowered (Concentration/Concern)")
            if brow_up > 0.3:
                 signals.append("Brows raised (Surprise/Interest)")
            if eye_squint > 0.4:
                signals.append("Eyes squinited (Skepticism/Focus)")
            if eye_wide > 0.3:
                signals.append("Eyes widened (Alertness/Shock)")

            # Mouth (Happiness / Sadness / Talking)
            smile = (averages.get('mouthSmileLeft', 0) + averages.get('mouthSmileRight', 0)) / 2
            frown = (averages.get('mouthFrownLeft', 0) + averages.get('mouthFrownRight', 0)) / 2
            mouth_open = averages.get('jawOpen', 0)
            corner_depress = (averages.get('mouthPressLeft', 0) + averages.get('mouthPressRight', 0)) / 2

            if smile > 0.4:
                intensity = "Slight" if smile < 0.6 else "Clear"
                signals.append(f"{intensity} smile detected")
            elif frown > 0.3 or corner_depress > 0.3:
                signals.append("Mouth corners depressed (Possble sadness/displeasure)")
            
            if mouth_open > 0.3:
                 # Check variance to distinguish talking vs jaw drop
                 jaw_variance = np.var(history.get('jawOpen', [0]))
                 if jaw_variance > 0.05:
                     signals.append("Active jaw movement (Speech)")
                 else:
                     signals.append("Mouth consistently open (Awe/Shock)")

            # Nose (Disgust)
            sneer = (averages.get('noseSneerLeft', 0) + averages.get('noseSneerRight', 0)) / 2
            if sneer > 0.3:
                signals.append("Nose sneering (Disgust/Dislike)")

            # Micro-expressions (Peak Analysis)
            # Detect momentary spikes that are not in the average
            micro_signals = []
            if peaks.get('browInnerUp', 0) > 0.7 and averages.get('browInnerUp', 0) < 0.3:
                micro_signals.append("Brief eyebrow flash")
            if peaks.get('mouthSmileLeft', 0) > 0.7 and averages.get('mouthSmileLeft', 0) < 0.3:
                micro_signals.append("Fleeting micro-smile")
            if peaks.get('eyeWideLeft', 0) > 0.6 and averages.get('eyeWideLeft', 0) < 0.2:
                 micro_signals.append("Momentary widening of eyes")
            
            if micro_signals:
                signals.append(f"Micro-expressions detected: {', '.join(micro_signals)}")

            # Overall Expressiveness
            total_activity = sum(np.var(v) for v in history.values()) / len(history)
            if total_activity > 0.01:
                signals.append("High facial expressiveness")
            else:
                signals.append("Stoic/Restrained expression")

            if not signals:
                return "Neutral expression; No significant cues detected."
            
            return "; ".join(signals)

        except Exception as e:
            print(f"MediaPipe analysis error: {e}")
            return f"Facial analysis error: {str(e)}"
    
    def _summarize_facial_data(self, au_data):
        """
        Summarize OpenFace Action Unit data into human-readable emotions
        
        Args:
            au_data: DataFrame with Action Unit intensities
            
        Returns:
            str: Human-readable emotional signals
        """
        signals = []
        
        # Define Action Unit columns (OpenFace format)
        au_cols = [col for col in au_data.columns if col.startswith('AU') and '_r' in col]
        
        if not au_cols:
            return "Neutral facial expressions observed"
        
        # Calculate mean intensities
        au_means = au_data[au_cols].mean()
        
        # Emotion detection based on Action Unit patterns
        
        # Sadness indicators (AU01 + AU04 + AU15)
        if 'AU01_r' in au_means and 'AU04_r' in au_means:
            if au_means.get('AU01_r', 0) > 2.0 and au_means.get('AU04_r', 0) > 2.0:
                signals.append("Consistent brow lowering suggesting concern or sadness")
        
        # Happiness indicators (AU06 + AU12)
        if 'AU06_r' in au_means and 'AU12_r' in au_means:
            if au_means.get('AU06_r', 0) > 2.0 and au_means.get('AU12_r', 0) > 2.0:
                signals.append("Authentic smile indicators with eye engagement")
        
        # Stress/Tension indicators (AU04 + AU07)
        if 'AU04_r' in au_means and 'AU07_r' in au_means:
            if au_means.get('AU04_r', 0) > 2.0 and au_means.get('AU07_r', 0) > 2.0:
                signals.append("Facial tension patterns suggesting stress")
        
        # Eye openness (AU05)
        if 'AU05_r' in au_means:
            if au_means.get('AU05_r', 0) < 1.0:
                signals.append("Reduced eye openness indicating fatigue or low mood")
            elif au_means.get('AU05_r', 0) > 3.0:
                signals.append("Widened eyes suggesting alertness or surprise")
        
        # Head pose analysis
        if 'pose_Rx' in au_data.columns:
            mean_pitch = au_data['pose_Rx'].mean()
            if mean_pitch < -15:
                signals.append("Downward head posture observed")
            elif mean_pitch > 15:
                signals.append("Upward head tilt observed")
        
        # Temporal consistency check
        if len(au_data) > 30:  # At least 1 second of video at 30fps
            # Check for sustained expressions
            for col in au_cols:
                if au_data[col].std() < 0.5 and au_means[col] > 2.0:
                    signals.append("Sustained facial expression maintained throughout")
                    break
        
        # Return summary
        if signals:
            return "; ".join(signals)
        else:
            return "Neutral facial expressions with minimal variation"
    
    def cleanup(self):
        """Delete all temporary files and directories"""
        try:
            # Delete individual temp files
            for file_path in self.temp_files:
                try:
                    if os.path.exists(file_path):
                        os.remove(file_path)
                except Exception as e:
                    print(f"File cleanup error: {e}")
            
            # Remove temp directory
            if self.temp_dir and os.path.exists(self.temp_dir):
                shutil.rmtree(self.temp_dir, ignore_errors=True)
            
            # Reset state
            self.temp_files = []
            self.temp_dir = None
            
        except Exception as e:
            print(f"Cleanup error: {e}")


def validate_video_file(file_path, max_size_mb=50):
    """
    Validate video file
    
    Args:
        file_path: Path to video file
        max_size_mb: Maximum file size in MB
        
    Returns:
        tuple: (is_valid, error_message)
    """
    # Check if file exists
    if not os.path.exists(file_path):
        return False, "Video file not found"
    
    # Check if file has size
    try:
        file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
        print(f"DEBUG: Validating video file. Size: {file_size_mb:.2f}MB, Path: {file_path}")
        
        if file_size_mb == 0:
             return False, "Video file is empty"
             
        if file_size_mb > max_size_mb:
            return False, f"Video file too large (max {max_size_mb}MB)"
        
        # Try to open with OpenCV - DISABLED for stability
        # cap = cv2.VideoCapture(file_path)
        # if not cap.isOpened():
        #    print(f"WARNING: OpenCV could not open video file: {file_path}. Proceeding based on file size.")
        #    return True, None
        
        # Check if video has frames (if opened successfully)
        # frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        # print(f"DEBUG: Video opened. Frame count: {frame_count}")
        
        # cap.release()
        print("DEBUG: Video validation skipped OpenCV check for stability.")
        return True, None
        
    except Exception as e:
        print(f"ERROR: Video validation exception: {str(e)}")
        # If we can't even check the size or something threw, fallback to allowing it if it exists
        if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
            return True, None
        return False, f"Video validation error: {str(e)}"
