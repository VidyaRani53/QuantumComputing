# Emotion Detection AI System

> **An advanced emotion detection and mental wellness support system powered by Google Gemini AI with free voice input capabilities**

[![React](https://img.shields.io/badge/React-18.x-blue)](https://reactjs.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green)](https://flask.palletsprojects.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-yellow)](https://python.org/)
[![License](https://img.shields.io/badge/License-Educational-orange)](LICENSE)

---

## 🌟 Overview

The **Emotion Detection AI System** is a full-stack web application that analyzes user emotions through text, voice, or video input, providing empathetic support and detailed emotional insights using Google's Gemini AI. The system features real-time speech recognition, video facial emotion analysis, multi-language support, and a beautiful, calming interface designed to create a safe space for emotional expression.

### Key Features

✅ **AI-Powered Emotion Detection** - Identifies emotional states with detailed explanations  
✅ **Free Voice Input** - Browser-based speech recognition (no API keys needed)  
✅ **Video Emotion Analysis** - Facial expression detection + speech analysis  
✅ **Multi-Language Support** - English, Telugu, Hindi, Mixed  
✅ **Real-Time Transcription** - Instant speech-to-text conversion  
✅ **Supportive Guidance** - Empathetic, human-like responses  
✅ **Privacy-Focused** - No data storage, secure processing  
✅ **Beautiful UI** - Calming animations, glassmorphism effects  

---

## 🚀 Quick Start

### Prerequisites

- **Node.js** (v14+) and **npm**
- **Python** (v3.8+) and **pip**
- **Google Gemini API Key** ([Get one here](https://ai.google.dev/))
- **FFmpeg** (for video feature) - [Installation Guide](./VIDEO_INSTALLATION.md)

### Installation

**1. Clone/Download the Project**
```bash
cd "c:\Users\SYAM\Downloads\GEC Projects\GEC Projects\New foldercolab2"
```

**2. Start Backend (Terminal 1)**
```bash
cd backend
pip install -r requirements.txt
python app.py
```
✅ Backend runs on `http://localhost:5000`

**3. Start Frontend (Terminal 2)**
```bash
cd frontend
npm install
npm start
```
✅ Frontend runs on `http://localhost:3000`

**4. Access the Application**
```
http://localhost:3000
```

---

## 📁 Project Structure

```
emotion-detection-ai/
├── backend/
│   ├── app.py                 # Flask API server with Gemini integration
│   ├── requirements.txt       # Python dependencies
│   └── test_imports.py        # Dependency verification
│
├── frontend/
│   ├── public/
│   │   └── index.html         # HTML template
│   ├── src/
│   │   ├── components/        # Reusable components (Navbar)
│   │   ├── pages/             # Page components
│   │   │   ├── Home.js/css    # Landing page
│   │   │   ├── About.js/css   # About page
│   │   │   ├── Features.js/css # Features page
│   │   │   ├── ChatPage.js/css # Main emotion detection interface
│   │   │   ├── audioHelpers.js # Speech recognition logic
│   │   │   └── audioStyles.css # Audio UI styles
│   │   ├── App.js/css         # Root component with routing
│   │   └── index.js/css       # React entry point and theme
│   └── package.json           # Node dependencies
│
├── README.md                  # This file
└── DOCUMENTATION.md          # Comprehensive technical documentation
```

---

## 💡 How It Works

### System Architecture

```
┌─────────────┐     ┌──────────────┐     ┌────────────────┐
│   Browser   │────▶│  Flask API   │────▶│  Gemini AI     │
│  (React UI) │◀────│  (Backend)   │◀────│  (Analysis)    │
└─────────────┘     └──────────────┘     └────────────────┘
      │
      ▼
┌─────────────┐
│ Web Speech  │
│     API     │
└─────────────┘
```

### User Workflows

**Text Input:**
1. Type your message
2. Select language
3. Click "Analyze Emotion"
4. View detailed emotional analysis

**Voice Input:**
1. Click "Start Recording"
2. Speak naturally
3. Watch real-time transcription
4. Click "Stop Recording"
5. Analyze transcribed text

**Video Input:**
1. Switch to Video mode
2. Record with camera OR upload video file
3. System extracts:
   - Speech content (transcription)
   - Facial emotions (expressions, posture)
4. Click "Analyze Video"
5. View combined emotion analysis

---

## 🎨 Core Features Explained

### 1. Emotion Detection Engine

Analyzes user input to identify:
- **Primary emotions** (happy, sad, anxious, etc.)
- **Mixed emotions** (anxious but hopeful)
- **Emotional signals** (key phrases indicating emotions)
- **Detailed explanations** (why this emotion was detected)
- **Supportive guidance** (8-12 sentences of empathetic support)

### 2. Free Speech Recognition

Uses the browser's **Web Speech API** for:
- ✅ Zero cost (no API keys)
- ✅ Real-time transcription
- ✅ 50+ languages supported
- ✅ Works in Chrome, Edge, Safari

### 3. Multi-Language Support

- **English** - Full support
- **Telugu** (తెలుగు) - Full support
- **Hindi** (हिंदी) - Full support
- **Mixed** - Multilingual input with English output

### 4. Video Emotion Analysis (NEW!)

Analyzes emotions from video using **parallel processing**:

**Facial Emotion Detection:**
- Uses OpenFace 3.0 for detailed facial analysis
- Detects Action Units (AU) for precise emotion mapping
- Analyzes head posture and movement patterns
- Falls back to OpenCV if OpenFace unavailable
- Provides human-readable emotional signals

**Speech Extraction:**
- Extracts audio from video using FFmpeg
- Transcribes speech (Whisper API integration)
- Combines with facial data for comprehensive analysis

**Processing Pipeline:**
```
Video Input → Audio Extraction → Speech Transcription
            ↓
         Facial Analysis → Action Units → Emotion Signals
            ↓
    Combined Data → Gemini AI → Emotion Analysis
```

**Privacy & Security:**
- No permanent video storage
- Temporary files deleted after processing
- All processing happens locally on backend
- Only text data sent to Gemini AI

**See [VIDEO_INSTALLATION.md](./VIDEO_INSTALLATION.md) for setup instructions**

### 5. Privacy & Security

- 🔒 No conversation data stored
- 🔒 In-memory cache only (60s TTL)
- 🔒 Server-side API calls (protects keys)
- 🔒 Rate limiting & input validation

---

## 🔌 API Endpoints

### POST /api/chat
Analyzes user input for emotion detection

**Request:**
```json
{
  "message": "I'm feeling overwhelmed with work",
  "language": "English"
}
```

**Response:**
```json
{
  "response": "Feeling: Stressed and overwhelmed\nEmotional Signals: feeling overwhelmed, with work\nWhy: ...\nSupportive Guidance: ...",
  "cached": false
}
```

### POST /api/analyze-video
Analyze emotion from video with facial and speech data

**Request:**
```
Content-Type: multipart/form-data

video: <binary video file>
language: "English" | "Telugu" | "Hindi" | "Mixed"
```

**Response:**
```json
{
  "response": "Feeling: Anxious...\nEmotional Signals: ...",
  "transcription": "I'm feeling really stressed...",
  "facial_emotions": "Consistent brow lowering; Reduced eye openness",
  "success": true
}
```

### GET /api/health
Health check endpoint

**Response:**
```json
{
  "status": "ok"
}
```

---

## 🛠️ Technology Stack

### Frontend
- **React 18** - UI framework
- **React Router 6** - Navigation
- **CSS3** - Styling with animations
- **Web Speech API** - Voice recognition

### Backend
- **Flask 3.0** - Web framework
- **Flask-CORS 4.0** - Cross-origin support
- **Google GenAI 0.2.2** - Gemini AI integration

### AI & Services
- **Google Gemini 2.5 Flash** - Emotion analysis
- **Web Speech API** - Speech recognition

---

## 📚 Documentation

For comprehensive technical documentation, see:

### [DOCUMENTATION.md](./DOCUMENTATION.md)
Complete system documentation including:
- Architecture diagrams
- Implementation details
- Workflow diagrams
- Security specifications
- Development guides
- Deployment instructions

### Additional Resources
- [React Documentation](https://reactjs.org/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Google Gemini AI](https://ai.google.dev/)
- [Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API)

---

## 🎯 Use Cases

### Ideal For:
- ✅ Daily stress and anxiety management
- ✅ Emotional validation and support
- ✅ Understanding your feelings better
- ✅ Journaling and self-reflection
- ✅ Emotional awareness practice

### Not a Replacement For:
- ❌ Professional mental health care
- ❌ Medical or psychiatric treatment
- ❌ Crisis intervention
- ❌ Emergency mental health services

> **Important:** If you're experiencing a mental health crisis, please contact a mental health professional or crisis hotline immediately.

---

## 🔧 Configuration

### Backend Configuration

Edit `backend/app.py`:
```python
# Gemini API Key
API_KEY = "your-api-key-here"

# Server Settings
PORT = 5000
DEBUG = True

# Rate Limiting
min_request_interval = 2  # seconds
cache_duration = 60        # seconds
```

### Frontend Configuration

Edit `frontend/package.json`:
```json
{
  "proxy": "http://localhost:5000"
}
```

---

## 🐛 Troubleshooting

### Backend Issues

**Port already in use:**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <process_id> /F

# Linux/Mac
lsof -ti:5000 | xargs kill
```

**Missing dependencies:**
```bash
pip install --upgrade -r requirements.txt
```

### Frontend Issues

**Node modules error:**
```bash
rm -rf node_modules package-lock.json
npm install
```

**Build errors:**
```bash
npm cache clean --force
npm install
npm start
```

### API Issues

**Rate limit exceeded:**
- Wait 2 seconds between requests
- Check rate limiting settings

**Gemini API errors:**
- Verify API key is valid
- Check API quota limits
- Review error messages in console

---

## 🚀 Deployment

### Frontend (Vercel/Netlify)
```bash
npm run build
# Deploy build/ folder
```

### Backend (Heroku/Railway)
```bash
# Create Procfile
echo "web: python app.py" > Procfile

# Deploy
git push heroku main
```

### Environment Variables
```bash
# Production
GEMINI_API_KEY=your_api_key
FLASK_ENV=production
CORS_ORIGINS=https://yourdomain.com
```

---

## 📈 Future Enhancements

- [ ] User accounts and authentication
- [ ] Conversation history storage
- [ ] Mood tracking analytics
- [ ] Voice output (text-to-speech)
- [ ] Mobile applications (iOS/Android)
- [ ] Crisis detection and referrals
- [ ] Professional resource integration
- [ ] Multilingual UI translations

---

## 📝 License

This project is created for **educational and demonstration purposes**.

---

## 🙏 Acknowledgments

- **Google Gemini AI** - Advanced language model
- **React Team** - Amazing UI framework
- **Flask Team** - Lightweight backend framework
- **Web Speech API** - Free browser-based speech recognition

---

## 📧 Support

For questions or issues:
1. Check [DOCUMENTATION.md](./DOCUMENTATION.md)
2. Review troubleshooting section above
3. Check code comments in source files
4. Contact project maintainer

---

## 🌟 Project Highlights

This project demonstrates:
- ✨ Modern full-stack web development
- ✨ AI integration with Gemini
- ✨ Real-time speech recognition
- ✨ Responsive UI design
- ✨ RESTful API architecture
- ✨ Privacy-focused development
- ✨ Multi-language support
- ✨ Emotional design principles

---

**Built with 💜 for emotional wellness and mental health support**

*Last Updated: January 2026*
