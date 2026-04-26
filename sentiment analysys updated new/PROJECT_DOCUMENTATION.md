# Emotion Detection AI System - Project Documentation

## Overview

AI-powered emotion detection system that analyzes user emotions through **text, voice, or video** input and provides empathetic support using Google Gemini AI.

---

## Core Features

- **Text Analysis** - Type your thoughts and get emotion analysis
- **Voice Input** - Real-time speech recognition (browser-native, free)
- **Video Analysis** - Facial expression + speech analysis using MediaPipe
- **Multilingual** - Supports English, Telugu, Hindi, Mixed
- **Privacy-First** - No data storage, temporary processing only

---

## Technology Stack

### Frontend
- **React 18.2.0** - UI framework
- **React Router 7.11.0** - Routing
- **Web Speech API** - Free voice recognition
- **MediaRecorder API** - Video/audio recording

### Backend
- **Flask 3.0.0** - REST API server
- **Google GenAI 0.2.2** - Gemini AI integration
- **OpenCV 4.8.1.78** - Video processing
- **MediaPipe** - Facial emotion detection (52 blendshapes)
- **FFmpeg** - Audio extraction from video

---

## Architecture

```
User Browser (React)
    ↓
Flask API Server
    ↓
Google Gemini AI + MediaPipe Face Mesh
```

### Input Modes

1. **Text Mode**: User types → Gemini analyzes → Response
2. **Voice Mode**: Web Speech API transcribes → Gemini analyzes → Response
3. **Video Mode**: MediaPipe extracts facial emotions + FFmpeg extracts audio → Combined analysis → Gemini → Response

---

## Project Structure

```
New foldercolab2/
├── backend/
│   ├── app.py                    # Flask API server
│   ├── video_processor.py        # Video processing with MediaPipe
│   ├── requirements.txt          # Python dependencies
│   └── face_landmarker.task      # MediaPipe model (3.7MB)
│
└── frontend/
    ├── src/
    │   ├── App.js                # Root component
    │   ├── pages/
    │   │   ├── ChatPage.js       # Main interface
    │   │   ├── audioHelpers.js   # Voice recording logic
    │   │   └── videoHelpers.js   # Video recording logic
    │   └── components/
    │       └── Navbar.js         # Navigation
    └── package.json              # Node dependencies
```

---

## Installation

### Prerequisites
- Node.js v14+
- Python 3.8+
- FFmpeg ([Installation guide](./VIDEO_INSTALLATION.md))
- Google Gemini API Key

### Setup

**1. Backend**
```bash
cd backend
pip install -r requirements.txt

# Edit app.py - add your API key
API_KEY = "your-gemini-api-key"

python app.py
```
✅ Runs on `http://localhost:5000`

**2. Frontend**
```bash
cd frontend
npm install
npm start
```
✅ Runs on `http://localhost:3000`

---

## How It Works

### Text/Voice Mode Workflow
```
1. User inputs text or speaks
2. Frontend sends to /api/chat endpoint
3. Backend creates prompt with user input + language
4. Gemini AI analyzes emotion
5. Response returned with:
   - Detected emotion
   - Emotional signals (keywords)
   - Explanation why
   - Supportive guidance (8-12 sentences)
```

### Video Mode Workflow
```
1. User records video or uploads file
2. Frontend sends to /api/analyze-video endpoint
3. Backend processes in parallel:
   - FFmpeg extracts audio → transcription
   - MediaPipe analyzes frames → facial emotions (52 blendshapes)
4. Combined data sent to Gemini AI
5. Comprehensive emotion analysis returned
6. Temporary files deleted
```

### MediaPipe Facial Analysis
Detects **52 facial blendshapes** including:
- Eye movements (blink, squint, wide)
- Mouth expressions (smile, frown, pucker)
- Eyebrow positions (raise, lower)
- Jaw movements, nose wrinkle, cheek puff

Maps to emotions: Happy, Sad, Angry, Surprise, Disgust, Fear

---

## API Endpoints

### POST /api/chat
Analyze emotion from text/voice

**Request:**
```json
{
  "message": "I'm feeling overwhelmed",
  "language": "English"
}
```

**Response:**
```json
{
  "response": "Feeling: Stressed...\nEmotional Signals: ...\nWhy: ...\nSupportive Guidance: ...",
  "cached": false
}
```

### POST /api/analyze-video
Analyze emotion from video

**Request:** `multipart/form-data`
- `video`: Video file (max 50MB)
- `language`: English/Telugu/Hindi/Mixed
- `transcription`: Optional pre-transcribed text

**Response:**
```json
{
  "response": "Feeling: ...",
  "transcription": "...",
  "facial_emotions": "Consistent smile, raised cheeks...",
  "success": true
}
```

### GET /api/health
Health check - returns `{"status": "ok"}`

---

## Key Implementation Details

### Backend (`app.py`)

**Main Functions:**
- `validate_input()` - Validates text length (5-5000 chars)
- `create_prompt()` - Builds Gemini prompt with multilingual support
- `chat()` - Text/voice analysis endpoint
- `analyze_video()` - Video analysis endpoint

**Features:**
- Request caching (60 sec TTL, SHA-256 hash-based)
- Rate limiting (2 sec between requests)
- Debug logging to `.cursor/debug.log`

### Video Processor (`video_processor.py`)

**Key Methods:**
- `process_video()` - Main pipeline
- `extract_audio()` - FFmpeg audio extraction
- `analyze_facial_emotions()` - MediaPipe Face Mesh analysis
- `_fallback_facial_analysis()` - Advanced blendshape detection
- `cleanup()` - Delete temporary files

### Frontend (`ChatPage.js`)

**State Management:**
- Input mode (text/voice/video)
- Recording state
- Transcribed text
- Video blob
- AI response

**Helper Modules:**
- `audioHelpers.js` - Speech recognition, microphone permissions
- `videoHelpers.js` - Video recording, upload validation

---

## Security & Privacy

✅ **No data storage** - All processing in-memory only  
✅ **60-second cache** - Temporary duplicate detection  
✅ **Auto cleanup** - Video files deleted after processing  
✅ **Server-side API** - Gemini key not exposed to browser  
✅ **No user accounts** - No tracking or personal data  

**Recommendations for Production:**
- Use environment variables for API keys
- Enable HTTPS
- Implement per-IP rate limiting
- Add input sanitization

---

## Testing

**Manual Test Checklist:**
- [ ] Text input with all languages
- [ ] Voice recording and transcription
- [ ] Video recording with camera
- [ ] Video file upload
- [ ] Permission handling (mic/camera)
- [ ] Error messages
- [ ] File size validation (>50MB)

**Health Check:**
```bash
curl http://localhost:5000/api/health
```

---

## Deployment

### Frontend (Vercel/Netlify)
```bash
cd frontend
npm run build
# Deploy build/ folder
```

### Backend (Heroku/Railway)
```bash
cd backend
echo "web: python app.py" > Procfile
# Set environment variable: GEMINI_API_KEY
```

### Environment Variables
```bash
GEMINI_API_KEY=your_api_key
FLASK_ENV=production
CORS_ORIGINS=https://yourdomain.com
```

---

## Troubleshooting

**Port already in use:**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <id> /F
```

**FFmpeg not found:**
- Install FFmpeg and add to PATH
- Restart terminal
- Verify: `ffmpeg -version`

**Camera/mic access denied:**
- Check browser permissions
- Grant access when prompted
- Use HTTPS in production

---

## Future Enhancements

- User accounts and conversation history
- Mood tracking analytics with charts
- Voice output (text-to-speech)
- Mobile apps (iOS/Android)
- Crisis detection and hotline referrals

---

## Key Files Reference

| File | Lines | Purpose |
|------|-------|---------|
| `backend/app.py` | 508 | Flask API server |
| `backend/video_processor.py` | 479 | Video processing |
| `frontend/src/pages/ChatPage.js` | 715 | Main UI |
| `frontend/src/pages/audioHelpers.js` | 298 | Voice logic |
| `frontend/src/pages/videoHelpers.js` | 226 | Video logic |

---

## Quick Reference

**Run Project:**
```bash
# Terminal 1
cd backend && python app.py

# Terminal 2  
cd frontend && npm start
```

**Access:** `http://localhost:3000`

**Dependencies:**
- Backend: `pip install -r requirements.txt`
- Frontend: `npm install`
- External: FFmpeg installation required for video

---

**Last Updated:** January 2026  
**Status:** Active Development  
**License:** Educational Use

For detailed documentation, see [COMPREHENSIVE_DOCUMENTATION.md](./COMPREHENSIVE_DOCUMENTATION.md)
