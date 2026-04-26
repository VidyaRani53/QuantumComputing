# Video Emotion Analysis - Installation Guide

## Prerequisites

Before using the video emotion analysis feature, you need to install the following tools:

---

## 1. FFmpeg (Required)

FFmpeg is **required** for extracting audio from video files.

### Windows Installation

**Method 1: Using Chocolatey (Recommended)**
```powershell
# Install Chocolatey if you don't have it
# Then run:
choco install ffmpeg
```

**Method 2: Manual Installation**
1. Download FFmpeg from: https://ffmpeg.org/download.html
2. Choose "Windows builds from gyan.dev"
3. Download the "ffmpeg-release-essentials.zip"
4. Extract to `C:\ffmpeg`
5. Add to PATH:
   - Open "Environment Variables"
   - Edit "Path" in System variables
   - Add `C:\ffmpeg\bin`
   - Click OK

**Verify Installation:**
```powershell
ffmpeg -version
```

---

## 2. Python Dependencies (Required)

Install the required Python packages:

```bash
cd backend
pip install -r requirements.txt
```

**New dependencies installed:**
- `opencv-python` - For video processing and face detection
- `pandas` - For analyzing OpenFace output
- `ffmpeg-python` - Python wrapper for FFmpeg

---

## 3. OpenFace 3.0 (Optional)

OpenFace provides advanced facial emotion analysis. If not installed, the system will use **OpenCV as a fallback** for basic face detection.

### Why OpenFace?

**With OpenFace:**
- Detailed Action Unit (AU) analysis
- Precise emotion detection (sadness, happiness, anger, etc.)
- Head pose tracking
- Temporal consistency analysis

**Without OpenFace (OpenCV fallback):**
- Basic face detection
- Simple presence/positioning indicators
- Still functional, but less detailed

### Windows Installation (Advanced)

> **Note:** OpenFace installation is complex. Skip this if you're okay with the OpenCV fallback.

1. **Install Visual Studio 2019 or later** with C++ tools
2. **Install CMake** (https://cmake.org/download/)
3. **Clone OpenFace:**
   ```bash
   git clone https://github.com/TadasBaltrusaitis/OpenFace.git
   cd OpenFace
   ```

4. **Build OpenFace:**
   ```bash
   mkdir build
   cd build
   cmake -G "Visual Studio 16 2019" ..
   cmake --build . --config Release
   ```

5. **Add to PATH:**
   - Add `OpenFace\build\bin\Release` to your system PATH

6. **Verify Installation:**
   ```bash
   FeatureExtraction -h
   ```

**Troubleshooting:**
- If build fails, ensure all Visual Studio C++ components are installed
- Check the OpenFace GitHub for detailed Windows build instructions

---

## Testing the Installation

### 1. Start Backend
```bash
cd backend
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

### 2. Start Frontend
```bash
cd frontend
npm start
```

### 3. Test Video Feature

1. Navigate to http://localhost:3000/chat
2. Switch to **Video** mode
3. Try recording or uploading a short video
4. Click "Analyze Video"

**Expected behavior:**
- With FFmpeg: Audio extraction works
- With OpenFace: Detailed facial emotion analysis
- Without OpenFace: Basic face detection fallback

---

## Verification Checklist

- [ ] FFmpeg installed and in PATH
- [ ] Python dependencies installed
- [ ] Backend starts without errors
- [ ] Frontend loads video UI
- [ ] Can record video with camera
- [ ] Can upload video file
- [ ] Video analysis processes successfully

---

## Common Issues

### Issue: "FFmpeg not found"
**Solution:** Ensure FFmpeg is in your system PATH. Restart terminal after adding to PATH.

### Issue: "Camera access denied"
**Solution:** Grant camera/microphone permissions in browser settings.

### Issue: "Video file too large"
**Solution:** Video files must be under 50MB. Compress your video or record shorter clips.

### Issue: "OpenFace not found" warning
**Solution:** This is normal if you didn't install OpenFace. The system will use OpenCV fallback automatically.

### Issue: Backend import errors
**Solution:** 
```bash
pip install --upgrade -r requirements.txt
```

---

## Feature Capabilities

### What the System Can Do:

**Speech Analysis:**
- Extract audio from video using FFmpeg
- Transcribe speech using Whisper API (if available)
- Detect emotions from spoken words

**Facial Analysis:**
- Detect consistent emotions in facial expressions
- Identify temporal patterns (sustained vs. fleeting expressions)
- Analyze head posture and movement
- Extract meaningful emotional signals

**Combined Analysis:**
- Merge speech and facial data
- Send structured text to Gemini AI
- Provide comprehensive emotion analysis
- Deliver supportive guidance based on both modalities

---

## Next Steps

After installation:
1. Read the updated README.md for usage instructions
2. Try the video feature with test videos
3. Check the project documentation for technical details

---

## Need Help?

- Check backend logs for error messages
- Verify all dependencies are installed
- Ensure camera/microphone permissions are granted
- Review the implementation plan for architecture details

**Happy analyzing! 🎥😊**
