# Comprehensive Project Documentation
## Emotion Detection AI System

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Project Objectives](#project-objectives)
3. [System Architecture](#system-architecture)
4. [Technologies Used](#technologies-used)
5. [Implementation Details](#implementation-details)
6. [Working Model](#working-model)
7. [Complete Workflow](#complete-workflow)
8. [API Specifications](#api-specifications)
9. [Frontend Architecture](#frontend-architecture)
10. [Backend Architecture](#backend-architecture)
11. [Security & Privacy](#security--privacy)
12. [Installation & Setup](#installation--setup)
13. [Testing & Verification](#testing--verification)
14. [Deployment Guide](#deployment-guide)
15. [Future Enhancements](#future-enhancements)

---

## 1. Project Overview

### 1.1 Introduction

The **Emotion Detection AI System** is a sophisticated full-stack web application designed to analyze and understand human emotions through multiple input modalities. Built with modern web technologies and powered by Google's Gemini 2.5 Flash AI, the system provides empathetic, human-like emotional support and detailed emotional insights.

### 1.2 Core Capabilities

The system accepts three types of input:
- **Text Input**: Direct typing of emotional state or concerns
- **Voice Input**: Real-time speech recognition using browser-native Web Speech API
- **Video Input**: Comprehensive analysis combining facial expressions and speech

### 1.3 Key Differentiators

- **Free Voice Recognition**: No API costs using browser-native Web Speech API
- **Advanced Video Analysis**: MediaPipe Face Mesh for 52 facial blendshapes
- **Multilingual Support**: English, Telugu, Hindi, and mixed-language modes
- **Privacy-First Design**: No data storage, temporary processing only
- **Empathetic AI**: Context-aware, supportive responses from Gemini AI

---

## 2. Project Objectives

### 2.1 Primary Objectives

1. **Emotion Understanding**: Accurately identify and explain emotional states from user input
2. **Emotional Support**: Provide empathetic, validating responses that help users feel heard
3. **Accessibility**: Enable multiple input methods for different user preferences and abilities
4. **Privacy Protection**: Process emotions without storing personal data
5. **Multilingual Inclusivity**: Support multiple languages to reach broader audiences

### 2.2 Target Use Cases

- Daily stress and anxiety management
- Emotional validation and self-awareness
- Journaling and self-reflection
- Understanding complex or mixed emotions
- Practicing emotional vocabulary and expression

### 2.3 Non-Objectives (Important Limitations)

⚠️ **This system is NOT:**
- A replacement for professional mental health care
- A medical or psychiatric treatment tool
- A crisis intervention service
- A diagnostic tool for mental health conditions

---

## 3. System Architecture

### 3.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        User Browser                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Text UI    │  │  Voice UI    │  │   Video UI   │     │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘     │
│         │                  │                  │              │
│         └──────────────────┼──────────────────┘              │
│                            │                                 │
│                   ┌────────▼────────┐                       │
│                   │  React Frontend │                       │
│                   │  (Port 3000)    │                       │
│                   └────────┬────────┘                       │
└────────────────────────────┼──────────────────────────────┘
                             │ HTTP/REST
                    ┌────────▼────────┐
                    │  Flask Backend  │
                    │  (Port 5000)    │
                    └────────┬────────┘
                             │
        ┏━━━━━━━━━━━━━━━━━━┻━━━━━━━━━━━━━━━━━━┓
        ┃                                        ┃
┌───────▼────────┐                    ┌─────────▼─────────┐
│ Video Processor│                    │   Gemini AI API   │
│   MediaPipe    │                    │  (Emotion Core)   │
│   FFmpeg       │                    │                   │
└────────────────┘                    └───────────────────┘
```

### 3.2 Component Interaction Flow

```mermaid
graph TB
    A[User] --> B{Input Type}
    B -->|Text| C[React ChatPage]
    B -->|Voice| D[Web Speech API]
    B -->|Video| E[MediaRecorder API]
    
    D --> F[Real-time Transcription]
    F --> C
    
    E --> G[Video Blob]
    G --> H[Flask Backend]
    
    C --> I[Flask /api/chat]
    H --> J[Video Processor Module]
    
    J --> K[FFmpeg Audio Extract]
    J --> L[MediaPipe Face Analysis]
    
    K --> M[Speech Transcription]
    L --> N[Facial Emotion Data]
    
    M --> O[Combine Data]
    N --> O
    
    I --> P[Gemini AI]
    O --> P
    
    P --> Q[Emotion Analysis]
    Q --> R[Supportive Response]
    R --> S[User Display]
```

### 3.3 Data Flow Diagram

**Text/Voice Input:**
```
User Input → React → Flask API → Gemini AI → Response → User
```

**Video Input:**
```
Video Recording → Upload → FFmpeg (Audio) → Transcription
                          → MediaPipe (Facial) → Blendshapes
                                                     ↓
                          Combined Data → Gemini AI → Response → User
```

---

## 4. Technologies Used

### 4.1 Frontend Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| **React** | 18.2.0 | UI framework for component-based architecture |
| **React Router** | 7.11.0 | Client-side routing and navigation |
| **Web Speech API** | Native | Browser-based speech recognition (free) |
| **MediaRecorder API** | Native | Video/audio recording |
| **CSS3** | - | Styling with animations, glassmorphism effects |
| **JavaScript (ES6+)** | - | Application logic |

### 4.2 Backend Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| **Flask** | 3.0.0 | Python web framework for REST API |
| **Flask-CORS** | 4.0.0 | Cross-origin resource sharing |
| **Google GenAI** | 0.2.2 | Gemini AI Python SDK |
| **OpenCV** | 4.8.1.78 | Video processing and frame extraction |
| **Pandas** | 2.0.3 | Data analysis for facial emotion data |
| **FFmpeg-Python** | 0.2.0 | Audio extraction from video |
| **OpenAI** | Latest | Whisper API for speech transcription (optional) |

### 4.3 AI & Machine Learning

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Emotion Analysis** | Google Gemini 2.5 Flash | Natural language understanding and empathetic response generation |
| **Facial Analysis** | MediaPipe Face Mesh | 52 blendshape detection for facial expressions |
| **Speech Recognition** | Web Speech API | Real-time voice-to-text conversion |
| **Speech Transcription** | OpenAI Whisper (optional) | High-quality audio transcription |

### 4.4 Development Tools

- **Node.js** (v14+): JavaScript runtime for development
- **npm**: Package management
- **Git**: Version control
- **FFmpeg**: Multimedia processing (external dependency)

---

## 5. Implementation Details

### 5.1 Backend Implementation

#### 5.1.1 Main Application (app.py)

**Key Functions:**

1. **`log_debug(location, message, data, hypothesis_id)`**
   - Purpose: Debug logging for agent workflow tracking
   - Logs to: `.cursor/debug.log`

2. **`get_request_hash(user_input)`**
   - Purpose: Generate SHA-256 hash for duplicate detection
   - Returns: Hash string for caching

3. **`validate_input(user_input)`**
   - Purpose: Input validation and sanitization
   - Checks: Length (5-5000 chars), content type
   - Raises: ValueError on invalid input

4. **`create_prompt(user_input, language, facial_emotion_data)`**
   - Purpose: Generate emotion detection prompt for Gemini AI
   - Parameters:
     - `user_input`: User's text/transcription
     - `language`: English/Telugu/Hindi/Mixed
     - `facial_emotion_data`: Optional facial analysis results
   - Returns: Formatted prompt with instructions

5. **`chat()` [POST /api/chat]**
   - Purpose: Main emotion analysis endpoint
   - Flow:
     - Validate input
     - Check cache for duplicates
     - Rate limiting (2 sec between requests)
     - Call Gemini AI
     - Cache response (60 sec TTL)
   - Returns: JSON with emotion analysis

6. **`transcribe_audio()` [POST /api/transcribe]**
   - Purpose: Transcribe audio using Whisper API (optional)
   - Flow:
     - Receive audio file
     - Call OpenAI Whisper
     - Return transcription
   - Returns: JSON with text transcription

7. **`analyze_video()` [POST /api/analyze-video]**
   - Purpose: Comprehensive video emotion analysis
   - Flow:
     - Receive video file + language
     - Save to temporary location
     - Process via VideoProcessor
     - Extract transcription + facial emotions
     - Send combined data to Gemini
     - Cleanup temporary files
   - Returns: JSON with full analysis

8. **`health()` [GET /api/health]**
   - Purpose: Health check endpoint
   - Returns: `{"status": "ok"}`

**Configuration:**
```python
API_KEY = "your-gemini-api-key"
cache_duration = 60  # seconds
min_request_interval = 2  # seconds
PORT = 5000
DEBUG = True
```

#### 5.1.2 Video Processor (video_processor.py)

**Class: VideoProcessor**

**Methods:**

1. **`__init__()`**
   - Initializes temporary directory and file tracking

2. **`process_video(video_path, language)`**
   - Main processing pipeline
   - Calls audio extraction and facial analysis in parallel
   - Returns: Combined results dict

3. **`extract_audio(video_path)`**
   - Uses FFmpeg to extract audio track
   - Command: `ffmpeg -i video.webm -vn -acodec pcm_s16le audio.wav`
   - Returns: Path to audio file

4. **`analyze_facial_emotions(video_path)`**
   - Checks for OpenFace availability
   - Falls back to MediaPipe if unavailable
   - Returns: Human-readable emotion summary

5. **`_check_openface()`**
   - Checks if OpenFace `FeatureExtraction` is in PATH
   - Returns: Boolean

6. **`_fallback_facial_analysis(video_path)`**
   - **Advanced MediaPipe Face Mesh Analysis**
   - Detects 52 facial blendshapes including:
     - Eye movements (blink, squint, wide)
     - Mouth expressions (smile, frown, pucker)
     - Eyebrow positions (raise, lower)
     - Jaw movements
     - Nose wrinkle
     - Cheek puff
   - Analyzes temporal patterns (consistent vs. fleeting)
   - Maps blendshapes to emotions:
     - Happiness: mouth smile, cheek squint
     - Sadness: mouth frown, brow down
     - Surprise: brow raise, eye wide, jaw open
     - Anger: brow down, jaw forward
     - Disgust: nose wrinkle, lip raise
     - Fear: brow raise, eye wide
   - Returns: Detailed emotional signal summary

7. **`_summarize_facial_data(au_data)`**
   - Summarizes OpenFace Action Units
   - Identifies consistent emotions vs. fleeting
   - Returns: Human-readable text

8. **`cleanup()`**
   - Deletes all temporary files and directories

**Function: validate_video_file(file_path, max_size_mb)**
- Validates video file size and format
- Returns: (is_valid, error_message)

### 5.2 Frontend Implementation

#### 5.2.1 App Structure (App.js)

**Routing:**
```javascript
/ → Home.js (Landing page)
/about → About.js (About page)
/features → Features.js (Features page)
/chat → ChatPage.js (Main emotion detection interface)
```

#### 5.2.2 Main Interface (ChatPage.js)

**State Management:**

```javascript
// Input modes
const [inputMode, setInputMode] = useState('text') // text|voice|video

// Text mode
const [userInput, setUserInput] = useState('')
const [selectedLanguage, setSelectedLanguage] = useState('English')

// Voice mode
const [isRecording, setIsRecording] = useState(false)
const [recordingTime, setRecordingTime] = useState(0)
const [transcribedText, setTranscribedText] = useState('')

// Video mode
const [videoBlob, setVideoBlob] = useState(null)
const [isProcessing, setIsProcessing] = useState(false)

// Response
const [aiResponse, setAiResponse] = useState('')
const [isLoading, setIsLoading] = useState(false)
const [error, setError] = useState('')
```

**Key Functions:**

1. **`handleAnalyze()`**
   - Sends text/voice input to `/api/chat`
   - Displays AI response
   - Error handling

2. **`handleVideoAnalyze()`**
   - Sends video to `/api/analyze-video`
   - Combines transcription + facial data
   - Displays comprehensive analysis

3. **`handleReset()`**
   - Clears all inputs and responses
   - Resets UI state

#### 5.2.3 Audio Helpers (audioHelpers.js)

**Key Functions:**

1. **`checkMicrophonePermission()`**
   - Checks browser microphone permission state
   - Returns: 'granted'|'denied'|'prompt'|'unsupported'

2. **`requestMicrophonePermission(setError)`**
   - Requests microphone access
   - Handles errors and browser differences
   - Returns: Promise<boolean>

3. **`initializeSpeechRecognition(language)`**
   - Creates `webkitSpeechRecognition` or `SpeechRecognition` instance
   - Language mapping:
     - English → 'en-US'
     - Telugu → 'te-IN'
     - Hindi → 'hi-IN'
     - Mixed → 'en-US'
   - Configures: continuous, interimResults, maxAlternatives

4. **`startRecordingWithSpeech(...)`**
   - Starts MediaRecorder for audio capture
   - Starts speech recognition
   - Real-time transcription to UI
   - Timer tracking

5. **`stopRecordingWithSpeech(...)`**
   - Stops recording and recognition
   - Creates audio blob
   - Clears timer

6. **`formatTime(seconds)`**
   - Formats seconds as MM:SS

#### 5.2.4 Video Helpers (videoHelpers.js)

**Key Functions:**

1. **`startVideoRecording(...)`**
   - Requests camera + microphone via `getUserMedia`
   - Initializes speech recognition (parallel)
   - Creates MediaRecorder with codec: `video/webm;codecs=vp8,opus`
   - Starts timer
   - Returns: {success, stream} or {success: false, error}

2. **`stopVideoRecording(...)`**
   - Stops speech recognition
   - Stops MediaRecorder
   - Creates video blob
   - Stops all media tracks
   - Returns: Promise<Blob>

3. **`analyzeVideo(videoBlob, language, setIsProcessing, setError, transcription)`**
   - Creates FormData with video + language + transcription
   - POSTs to `/api/analyze-video`
   - Returns: Response data or throws error

4. **`validateVideoFile(file)`**
   - Checks file type (webm, mp4, quicktime)
   - Checks size (max 50MB)
   - Returns: {valid, error?}

5. **`formatVideoTime(seconds)`**
   - Formats seconds as MM:SS

---

## 6. Working Model

### 6.1 Text Mode Workflow

```
1. User types message in text area
2. Selects language (English/Telugu/Hindi/Mixed)
3. Clicks "Analyze Emotion"
   ↓
4. Frontend validates input (5-5000 chars)
5. Sends POST /api/chat with {message, language}
   ↓
6. Backend:
   - Checks cache for duplicate (SHA-256 hash)
   - Validates input
   - Rate limiting check (2 sec interval)
   - Creates Gemini prompt
   - Calls Gemini API
   - Caches response (60 sec TTL)
   ↓
7. Response parsed and displayed:
   - Feeling: [emotion]
   - Emotional Signals: [keywords]
   - Why: [explanation]
   - Supportive Guidance: [8-12 sentences]
```

### 6.2 Voice Mode Workflow

```
1. User clicks "Start Recording"
2. Browser requests microphone permission
   ↓
3. Permission granted:
   - MediaRecorder starts capturing audio
   - Web Speech API starts recognition
   - Timer starts counting
   ↓
4. Real-time transcription:
   - Speech API emits 'result' events
   - Interim results shown in real-time
   - Final results accumulated
   - Text displayed in UI
   ↓
5. User clicks "Stop Recording"
   - Recording stops
   - Recognition stops
   - Audio blob created (not used for transcription)
   ↓
6. User reviews transcribed text
7. Clicks "Analyze Emotion"
   ↓
8. Same flow as Text Mode with transcribed text
```

### 6.3 Video Mode Workflow

```
1. User switches to Video mode
2. OPTION A: Record Video
   - Click "Start Recording"
   - Browser requests camera + mic permission
   - MediaRecorder captures video+audio
   - Speech recognition runs in parallel
   - Real-time transcription shown
   - Click "Stop Recording"
   - Video blob created
   
   OR
   
   OPTION B: Upload Video
   - Click upload button
   - Select video file (webm/mp4, max 50MB)
   - File validated client-side
   ↓
3. User clicks "Analyze Video"
   ↓
4. Frontend:
   - Creates FormData
   - Uploads video blob + language + transcription
   - Shows processing spinner
   ↓
5. Backend (Video Processor):
   - Saves video to temp file
   - Parallel processing:
     a. FFmpeg extracts audio → .wav file
        (No transcription if already provided)
     b. MediaPipe analyzes video frames:
        - Detects 52 facial blendshapes per frame
        - Calculates average blendshape values
        - Identifies temporal patterns
        - Maps to emotions (happy/sad/angry etc.)
   - Combines results
   ↓
6. Backend (Gemini AI):
   - Creates comprehensive prompt:
     * Transcribed speech: "..."
     * Facial emotions: "Consistent smile, raised cheeks..."
     * Language: English
   - Sends to Gemini
   - Receives emotion analysis
   ↓
7. Backend cleanup:
   - Deletes temporary video file
   - Deletes temporary audio file
   ↓
8. Response sent to frontend:
   {
     "response": "Feeling: ...\nEmotional Signals: ...",
     "transcription": "...",
     "facial_emotions": "...",
     "success": true
   }
   ↓
9. Frontend displays:
   - Full emotion analysis
   - Transcription (collapsible)
   - Facial emotion data (collapsible)
```

### 6.4 Emotion Analysis Model (Gemini AI)

**Input Structure:**
```
User's input: [text/transcription]
Facial emotion analysis: [facial data or "Not provided"]
Language: [English/Telugu/Hindi/Mixed]

Instructions:
- Identify primary emotions
- Recognize mixed/complex emotions
- Extract emotional signals (keywords/phrases)
- Explain reasoning
- Provide 8-12 sentences of empathetic support
- Maintain safety (no medical advice, crisis detection)
```

**Output Structure:**
```
Feeling: [Primary emotion(s)]
Emotional Signals: [keywords/phrases]
Why: [2-3 sentences explaining the detection reasoning]

Supportive Guidance:
[8-12 sentences of empathetic, validating support]
[Addresses the specific emotions detected]
[Provides gentle coping suggestions when appropriate]
[Maintains warm, human-like tone]
[Respects user's autonomy]
```

---

## 7. Complete Workflow

### 7.1 System Initialization

**Backend Startup:**
```bash
cd backend
pip install -r requirements.txt
python app.py
```

1. Flask app initializes on port 5000
2. CORS enabled for frontend communication
3. Gemini AI client initialized with API key
4. Debug logging configured
5. Cache and rate limiting initialized

**Frontend Startup:**
```bash
cd frontend
npm install
npm start
```

1. React development server starts on port 3000
2. Proxy configured to backend (localhost:5000)
3. React Router initializes
4. Components load

### 7.2 User Journey Map

```
Landing Page (/) 
    → View features, about info
    → Click "Get Started" or "Try Now"
        ↓
Chat Page (/chat)
    → Select input mode (Text/Voice/Video)
    → Select language
        ↓
    [TEXT MODE]
        → Type message
        → Click "Analyze Emotion"
        → View response
        
    [VOICE MODE]
        → Grant microphone permission
        → Click "Start Recording"
        → Speak naturally
        → Watch real-time transcription
        → Click "Stop Recording"
        → Review/edit transcription
        → Click "Analyze Emotion"
        → View response
        
    [VIDEO MODE]
        → Grant camera + mic permission
        → Click "Record" or "Upload"
        → [if recording] Speak + show emotions
        → [if recording] Click "Stop"
        → Click "Analyze Video"
        → View comprehensive analysis
        ↓
    View Results
        → Read emotion analysis
        → Read supportive guidance
        → Click "Start Over" for new session
```

### 7.3 Data Processing Pipeline

**Pipeline Stages:**

1. **Input Capture**
   - Text: Direct keyboard input
   - Voice: MediaRecorder + Web Speech API
   - Video: MediaRecorder (video+audio)

2. **Data Validation**
   - Length checks (5-5000 chars for text)
   - File size checks (max 50MB for video)
   - Format validation
   - Permission verification

3. **Data Processing**
   - Text: Direct to Gemini
   - Voice: Transcription → Gemini
   - Video: 
     * Audio → [Optional] Whisper transcription
     * Video → MediaPipe blendshape analysis
     * Combined → Gemini

4. **AI Analysis**
   - Gemini receives structured prompt
   - Generates emotion analysis
   - Formats output

5. **Response Delivery**
   - JSON response to frontend
   - Rendered in UI with formatting
   - Error handling and user feedback

### 7.4 Error Handling Flow

```
Error occurs
    ↓
Categorize:
    - Input validation error → User-friendly message
    - Permission denied → Instructions to grant access
    - Network error → "Connection failed, retry"
    - API error → Generic "analysis failed" message
    - File too large → "Please use smaller file"
    ↓
Display error in UI (red alert box)
User can dismiss and retry
```

---

## 8. API Specifications

### 8.1 POST /api/chat

**Purpose:** Analyze emotion from text or transcribed speech

**Request:**
```http
POST /api/chat HTTP/1.1
Content-Type: application/json

{
  "message": "I'm feeling overwhelmed with work and deadlines",
  "language": "English"
}
```

**Request Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `message` | string | Yes | User input (5-5000 characters) |
| `language` | string | Yes | "English", "Telugu", "Hindi", or "Mixed" |

**Response (Success):**
```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "response": "Feeling: Stressed and overwhelmed\nEmotional Signals: feeling overwhelmed, work, deadlines\nWhy: The phrases 'feeling overwhelmed' and references to 'work and deadlines' indicate stress...\n\nSupportive Guidance:\n[8-12 sentences of empathetic support]",
  "cached": false
}
```

**Response (Error):**
```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "Message must be between 5 and 5000 characters"
}
```

**Status Codes:**
- 200: Success
- 400: Invalid input
- 429: Rate limit exceeded
- 500: Server error

### 8.2 POST /api/analyze-video

**Purpose:** Analyze emotion from video with facial expressions and speech

**Request:**
```http
POST /api/analyze-video HTTP/1.1
Content-Type: multipart/form-data; boundary=----WebKitFormBoundary

------WebKitFormBoundary
Content-Disposition: form-data; name="video"; filename="recording.webm"
Content-Type: video/webm

[binary video data]
------WebKitFormBoundary
Content-Disposition: form-data; name="language"

English
------WebKitFormBoundary
Content-Disposition: form-data; name="transcription"

I've been feeling really anxious lately
------WebKitFormBoundary--
```

**Request Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `video` | file | Yes | Video file (webm/mp4, max 50MB) |
| `language` | string | Yes | "English", "Telugu", "Hindi", or "Mixed" |
| `transcription` | string | No | Pre-transcribed speech (from Web Speech API) |

**Response (Success):**
```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "response": "Feeling: Anxious and worried\nEmotional Signals: feeling anxious, facial tension, lowered eyebrows\nWhy: Your words express anxiety, and facial analysis shows consistent brow furrowing...\n\nSupportive Guidance:\n[8-12 sentences]",
  "transcription": "I've been feeling really anxious lately",
  "facial_emotions": "Consistent brow lowering (AU4); Reduced eye openness; Occasional mouth tension",
  "success": true
}
```

**Response (Error):**
```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "Video file too large (max 50MB)",
  "success": false
}
```

**Status Codes:**
- 200: Success
- 400: Invalid file or parameters
- 500: Processing error

### 8.3 POST /api/transcribe (Optional)

**Purpose:** Transcribe audio using OpenAI Whisper

**Request:**
```http
POST /api/transcribe HTTP/1.1
Content-Type: multipart/form-data

[audio file data]
language: English
```

**Response:**
```json
{
  "transcription": "I've been feeling overwhelmed lately",
  "success": true
}
```

### 8.4 GET /api/health

**Purpose:** Health check

**Request:**
```http
GET /api/health HTTP/1.1
```

**Response:**
```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "status": "ok"
}
```

---

## 9. Frontend Architecture

### 9.1 Component Hierarchy

```
App.js (Root)
└── Router
    ├── Navbar.js (Persistent navigation)
    └── Routes
        ├── Home.js (Landing page)
        ├── About.js (About page)
        ├── Features.js (Features showcase)
        └── ChatPage.js (Main interface)
            ├── Mode Selector (Text/Voice/Video)
            ├── Language Selector
            ├── Text Input Area
            ├── Voice Controls (audioHelpers.js)
            ├── Video Controls (videoHelpers.js)
            └── Response Display
```

### 9.2 State Management

**Local State (useState):**
- User input and selections
- Recording state
- Loading/processing state
- Error messages
- AI responses

**Refs (useRef):**
- `mediaRecorderRef`: MediaRecorder instance
- `audioChunksRef`: Recorded audio chunks
- `videoChunksRef`: Recorded video chunks
- `timerRef`: Recording timer interval

**Effects (useEffect):**
- Cleanup on component unmount
- Stop media streams when switching modes

### 9.3 Styling Architecture

**Design System:**

```css
/* Color Palette */
--primary-color: #667eea (Purple)
--secondary-color: #764ba2 (Deep purple)
--accent-color: #f093fb (Light purple)
--text-color: #2d3748 (Dark gray)
--bg-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%)

/* Typography */
Font Family: 'Inter', 'Segoe UI', sans-serif
Headings: Bold, larger sizes
Body: Regular weight, 16px base

/* Effects */
Glassmorphism: backdrop-filter, blur, transparency
Animations: Smooth transitions, fade-ins, pulse effects
Shadows: Soft box-shadows for depth
Border Radius: 12-20px for modern look
```

**CSS Modules:**
- `App.css`: Global styles, layout
- `index.css`: Root styles, theme variables
- `ChatPage.css`: Main interface styles
- `audioStyles.css`: Voice mode UI
- `videoStyles.css`: Video mode UI
- `Home.css`: Landing page styles
- `About.css`: About page styles
- `Features.css`: Features page styles

### 9.4 User Experience Features

1. **Real-time Feedback**
   - Live transcription display
   - Recording timer
   - Processing spinners
   - Smooth animations

2. **Error Handling**
   - Clear error messages
   - Recovery suggestions
   - Permission request dialogs

3. **Responsive Design**
   - Mobile-friendly layouts
   - Touch-optimized controls
   - Adaptive spacing

4. **Accessibility**
   - Semantic HTML
   - ARIA labels (can be improved)
   - Keyboard navigation
   - High contrast text

---

## 10. Backend Architecture

### 10.1 Module Structure

```
backend/
├── app.py                    # Main Flask application
├── video_processor.py        # Video processing module
├── requirements.txt          # Python dependencies
├── face_landmarker.task      # MediaPipe model file (3.7MB)
└── models/                   # (Optional) ML models
```

### 10.2 Application Flow

```python
# Startup
1. Initialize Flask app
2. Configure CORS
3. Initialize Gemini AI client
4. Set up logging
5. Initialize cache and rate limiting

# Request Handling
1. Receive HTTP request
2. Route to appropriate endpoint
3. Validate input
4. Process request
5. Generate response
6. Send JSON response

# Video Processing
1. Receive video upload
2. Save to temp file
3. Create VideoProcessor instance
4. Extract audio (FFmpeg)
5. Analyze facial emotions (MediaPipe)
6. Combine results
7. Send to Gemini AI
8. Cleanup temp files
9. Return response
```

### 10.3 Caching Strategy

**Implementation:**
```python
request_cache = {}  # In-memory dictionary
cache_duration = 60  # seconds

# Cache key: SHA-256 hash of user input
key = hashlib.sha256(user_input.encode()).hexdigest()

# Cache structure:
{
  "key": {
    "response": "...",
    "timestamp": datetime.now()
  }
}

# Cache check:
if key in cache and (now - cache[key]['timestamp']) < 60s:
    return cached_response
```

**Benefits:**
- Prevents duplicate API calls
- Reduces latency for repeated queries
- Saves API costs

**Limitations:**
- Memory-only (lost on restart)
- Not suitable for production at scale
- No cache eviction policy

### 10.4 Rate Limiting

**Implementation:**
```python
last_request_time = None
min_request_interval = 2  # seconds

# Check:
if last_request_time and (now - last_request_time) < 2s:
    return error "Please wait before next request"
```

**Purpose:**
- Prevent API abuse
- Protect Gemini API quota
- Ensure better user experience

---

## 11. Security & Privacy

### 11.1 Privacy Measures

**Data Handling:**
- ✅ No database or persistent storage
- ✅ In-memory cache only (60 sec TTL)
- ✅ Temporary files deleted immediately after processing
- ✅ No conversation history stored
- ✅ No user accounts or tracking

**Video Processing:**
- ✅ Videos saved to temp directory only
- ✅ Automatic cleanup after analysis
- ✅ No video retention
- ✅ Only text data (transcription + facial summary) sent to Gemini

**API Communications:**
- ✅ API key stored server-side (not exposed to browser)
- ✅ HTTPS recommended for production
- ✅ CORS configured for specific origins

### 11.2 Security Considerations

**Input Validation:**
```python
# Length validation
if len(user_input) < 5 or len(user_input) > 5000:
    raise ValueError("Invalid input length")

# File size validation
max_size = 50 * 1024 * 1024  # 50MB
if file_size > max_size:
    raise ValueError("File too large")
```

**API Key Protection:**
- API key hardcoded in `app.py` (should use environment variables)
- Not exposed to frontend
- Should use `.env` file in production

**Recommendations for Production:**

1. **Environment Variables:**
   ```python
   import os
   API_KEY = os.getenv('GEMINI_API_KEY')
   ```

2. **HTTPS:**
   - Use SSL/TLS certificates
   - Encrypt data in transit

3. **Rate Limiting:**
   - Implement per-IP rate limiting
   - Use Redis for distributed rate limiting

4. **Input Sanitization:**
   - HTML escaping
   - SQL injection prevention (if database added)

5. **Authentication:**
   - Add user accounts if needed
   - JWT tokens for API authentication

### 11.3 Safety Features

**Content Safety:**
- Gemini AI has built-in safety filters
- Prevents harmful content generation
- No medical advice given

**Crisis Detection:**
- System includes note about limitations
- Encourages professional help for crises
- Not a replacement for mental health services

---

## 12. Installation & Setup

### 12.1 Prerequisites

**System Requirements:**
- **Operating System:** Windows 10+, macOS 10.15+, or Linux
- **Node.js:** v14 or higher
- **Python:** v3.8 or higher
- **FFmpeg:** Latest version (for video feature)
- **Browser:** Chrome, Edge, or Safari (for Web Speech API)

**Accounts & Keys:**
- Google Gemini API Key ([Get here](https://ai.google.dev/))
- (Optional) OpenAI API Key for Whisper transcription

### 12.2 Installation Steps

**Step 1: Clone/Download Project**
```bash
cd "path/to/project/New foldercolab2"
```

**Step 2: Install FFmpeg (Required for Video)**

*Windows (Chocolatey):*
```powershell
choco install ffmpeg
```

*Windows (Manual):*
1. Download from https://ffmpeg.org/download.html
2. Extract to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to PATH

*Verification:*
```bash
ffmpeg -version
```

**Step 3: Backend Setup**
```bash
cd backend
pip install -r requirements.txt
```

**Step 4: Configure API Key**

Edit `backend/app.py`:
```python
API_KEY = "your-gemini-api-key-here"
```

**Step 5: Frontend Setup**
```bash
cd ../frontend
npm install
```

### 12.3 Running the Application

**Terminal 1 (Backend):**
```bash
cd backend
python app.py
```
Output: `* Running on http://127.0.0.1:5000`

**Terminal 2 (Frontend):**
```bash
cd frontend
npm start
```
Output: `Compiled successfully! Browser opens at http://localhost:3000`

**Access Application:**
```
http://localhost:3000
```

### 12.4 Troubleshooting

**Issue: Port 5000 already in use**

*Windows:*
```powershell
netstat -ano | findstr :5000
taskkill /PID <process_id> /F
```

*Linux/Mac:*
```bash
lsof -ti:5000 | xargs kill
```

**Issue: Module not found errors**

*Backend:*
```bash
pip install --upgrade -r requirements.txt
```

*Frontend:*
```bash
rm -rf node_modules package-lock.json
npm install
```

**Issue: FFmpeg not found**
- Ensure FFmpeg is in PATH
- Restart terminal after adding to PATH
- Verify with `ffmpeg -version`

**Issue: Camera/microphone access denied**
- Check browser permissions
- Ensure HTTPS for production
- Grant permissions when prompted

---

## 13. Testing & Verification

### 13.1 Manual Testing Checklist

**Backend Tests:**

- [ ] Health endpoint: `GET http://localhost:5000/api/health`
- [ ] Chat endpoint with English text
- [ ] Chat endpoint with Telugu text
- [ ] Chat endpoint with Hindi text
- [ ] Chat endpoint with Mixed language
- [ ] Rate limiting (send requests < 2 sec apart)
- [ ] Input validation (too short, too long)
- [ ] Cache functionality (repeat same input)

**Frontend Tests:**

**Text Mode:**
- [ ] Type message and analyze
- [ ] Change language and analyze
- [ ] View formatted response
- [ ] Error handling (empty input)
- [ ] Reset functionality

**Voice Mode:**
- [ ] Grant microphone permission
- [ ] Start recording
- [ ] See real-time transcription
- [ ] Stop recording
- [ ] Analyze transcribed text
- [ ] Permission denied handling

**Video Mode:**
- [ ] Grant camera + mic permission
- [ ] Start video recording
- [ ] See real-time transcription
- [ ] Stop recording
- [ ] Analyze video
- [ ] Upload video file
- [ ] File size validation (> 50MB)
- [ ] File format validation

**UI/UX Tests:**
- [ ] Navigation between pages
- [ ] Responsive design on mobile
- [ ] Animations and transitions
- [ ] Error message display
- [ ] Loading states

### 13.2 Verification Scripts

**Backend Verification (verify_backend.py):**
Tests imports and basic functionality

**MediaPipe Verification (verify_mediapipe.py):**
Tests MediaPipe Face Mesh installation

**Import Test (test_imports.py):**
Verifies all Python dependencies

### 13.3 Testing Strategy

**Unit Tests (Recommended):**
```python
# Example: test_app.py
def test_validate_input():
    # Test too short
    with pytest.raises(ValueError):
        validate_input("Hi")
    
    # Test too long
    with pytest.raises(ValueError):
        validate_input("a" * 5001)
    
    # Test valid
    assert validate_input("I'm feeling happy") is None
```

**Integration Tests:**
```python
# Example: test_video_processor.py
def test_extract_audio():
    processor = VideoProcessor()
    audio_path = processor.extract_audio("test_video.webm")
    assert os.path.exists(audio_path)
    assert audio_path.endswith('.wav')
```

---

## 14. Deployment Guide

### 14.1 Production Checklist

**Backend:**
- [ ] Move API key to environment variables
- [ ] Set `DEBUG = False`
- [ ] Configure CORS for production domain
- [ ] Set up HTTPS
- [ ] Implement proper logging
- [ ] Add database for persistent storage (if needed)
- [ ] Set up Redis for caching (if needed)
- [ ] Configure rate limiting per IP

**Frontend:**
- [ ] Build production bundle: `npm run build`
- [ ] Update API endpoint URLs (remove `proxy`)
- [ ] Optimize images and assets
- [ ] Set up CDN for static files
- [ ] Configure CSP headers
- [ ] Enable gzip compression

### 14.2 Deployment Options

**Option 1: Vercel (Frontend) + Heroku (Backend)**

*Frontend (Vercel):*
```bash
cd frontend
npm run build
# Connect GitHub repo to Vercel
# Auto-deploy on push
```

*Backend (Heroku):*
```bash
cd backend
# Create Procfile
echo "web: python app.py" > Procfile

# Deploy
heroku create emotion-detection-api
git push heroku main

# Set environment variables
heroku config:set GEMINI_API_KEY=your_api_key
```

**Option 2: AWS (Complete)**

*Frontend (S3 + CloudFront):*
- Build: `npm run build`
- Upload `build/` to S3 bucket
- Configure CloudFront distribution
- Set up custom domain

*Backend (EC2 or Lambda):*
- EC2: Deploy Flask with Gunicorn + Nginx
- Lambda: Serverless Flask with AWS API Gateway

**Option 3: DigitalOcean/Railway/Render**

*Single Server Deployment:*
```bash
# Serve frontend as static files from Flask
app = Flask(__name__, static_folder='../frontend/build')

@app.route('/')
def serve():
    return send_from_directory(app.static_folder, 'index.html')
```

### 14.3 Environment Variables

**Create `.env` file:**
```bash
# Backend
GEMINI_API_KEY=your_gemini_api_key
OPENAI_API_KEY=your_openai_key_optional
FLASK_ENV=production
CORS_ORIGINS=https://yourdomain.com
PORT=5000

# Frontend (create-react-app)
REACT_APP_API_URL=https://api.yourdomain.com
```

**Load in app.py:**
```python
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv('GEMINI_API_KEY')
```

### 14.4 Performance Optimization

**Backend:**
- Use production WSGI server (Gunicorn, uWSGI)
- Enable gzip compression
- Implement Redis caching
- Optimize video processing (parallel)
- Set up CDN for face_landmarker.task file

**Frontend:**
- Code splitting
- Lazy loading
- Image optimization
- Minimize bundle size
- Enable service workers (PWA)

---

## 15. Future Enhancements

### 15.1 Planned Features

**1. User Accounts & Authentication**
- Sign up / login functionality
- JWT-based authentication
- User profiles

**2. Conversation History**
- Store past sessions (with consent)
- View history and trends
- Export data

**3. Mood Tracking Analytics**
- Emotion trends over time
- Visual charts and graphs
- Insights and patterns

**4. Voice Output (TTS)**
- Read supportive guidance aloud
- Text-to-speech integration
- Multi-language TTS

**5. Mobile Applications**
- React Native for iOS and Android
- Native camera/microphone integration
- Push notifications

**6. Enhanced Crisis Detection**
- Identify crisis keywords
- Provide mental health hotline info
- Emergency contact integration

**7. Professional Resource Integration**
- Connect to therapist directories
- Teletherapy integration
- Self-help resources

**8. Multilingual UI**
- Full UI translation
- Not just analysis language
- RTL language support

### 15.2 Technical Improvements

**1. Advanced Video Analysis**
- Emotion timeline (frame-by-frame)
- Voice tone analysis
- Body language detection

**2. WebRTC for Real-time Processing**
- Stream video frames to backend
- Live emotion feedback
- Reduced latency

**3. Offline Mode**
- Service workers
- Cached responses
- Background sync

**4. Improved Accessibility**
- Screen reader optimization
- Keyboard shortcuts
- High contrast mode

**5. Better Error Handling**
- Retry mechanisms
- Graceful degradation
- Detailed error logs

### 15.3 Research Opportunities

**1. Custom Emotion Models**
- Train on emotional speech datasets
- Fine-tune for cultural contexts
- Improve accuracy

**2. Multi-modal Fusion**
- Better integration of text + facial + voice
- Weighted emotion scoring
- Conflict resolution

**3. Personalization**
- Adapt to user's baseline emotions
- Learn from feedback
- Customized support styles

---

## Appendices

### A. File Reference

**Backend Files:**
- `app.py` (508 lines): Main Flask application
- `video_processor.py` (479 lines): Video processing module
- `requirements.txt` (8 lines): Python dependencies
- `face_landmarker.task` (3.7 MB): MediaPipe model
- `test_imports.py` (760 bytes): Dependency verification
- `verify_backend.py` (3.2 KB): Backend tests
- `verify_mediapipe.py` (2.1 KB): MediaPipe tests

**Frontend Files:**
- `src/App.js` (27 lines): Root component
- `src/index.js` (267 bytes): React entry point
- `src/pages/ChatPage.js` (715 lines): Main interface
- `src/pages/audioHelpers.js` (298 lines): Voice logic
- `src/pages/videoHelpers.js` (226 lines): Video logic
- `src/pages/Home.js`: Landing page
- `src/pages/About.js`: About page
- `src/pages/Features.js`: Features page
- `src/components/Navbar.js`: Navigation
- `package.json` (36 lines): Node dependencies

### B. Dependencies

**Backend (`requirements.txt`):**
```
flask==3.0.0
flask-cors==4.0.0
google-genai==0.2.2
opencv-python==4.8.1.78
pandas==2.0.3
ffmpeg-python==0.2.0
```

**Frontend (`package.json`):**
```json
{
  "react": "^18.2.0",
  "react-dom": "^18.2.0",
  "react-router-dom": "^7.11.0",
  "react-scripts": "5.0.1"
}
```

### C. MediaPipe Blendshapes Reference

**52 Facial Blendshapes Detected:**

*Eyes:*
- `eyeBlinkLeft`, `eyeBlinkRight`
- `eyeSquintLeft`, `eyeSquintRight`
- `eyeWideLeft`, `eyeWideRight`
- `eyeLookUpLeft`, `eyeLookUpRight`
- `eyeLookDownLeft`, `eyeLookDownRight`

*Brows:*
- `browDownLeft`, `browDownRight`
- `browInnerUp`
- `browOuterUpLeft`, `browOuterUpRight`

*Mouth:*
- `mouthSmileLeft`, `mouthSmileRight`
- `mouthFrownLeft`, `mouthFrownRight`
- `mouthPucker`, `mouthFunnel`
- `mouthOpen`, `jawOpen`
- `mouthLowerDownLeft`, `mouthLowerDownRight`
- `mouthUpperUpLeft`, `mouthUpperUpRight`
- And 20+ more mouth-related blendshapes

*Nose & Cheeks:*
- `noseSneerLeft`, `noseSneerRight`
- `cheekSquintLeft`, `cheekSquintRight`
- `cheekPuff`

*Jaw:*
- `jawForward`, `jawLeft`, `jawRight`

### D. API Response Examples

**Successful Emotion Analysis:**
```json
{
  "response": "Feeling: Anxious and overwhelmed\n\nEmotional Signals: feeling anxious, work stress, deadlines, can't sleep\n\nWhy: Your message contains clear indicators of anxiety through phrases like 'feeling anxious' and 'can't sleep.' The mention of work stress and deadlines suggests situational anxiety related to time pressure and responsibilities.\n\nSupportive Guidance:\nI hear that you're going through a challenging time right now. Feeling anxious about work and deadlines is completely valid, and many people experience these feelings when under pressure. It's important to acknowledge that your feelings are real and deserve attention. When we're overwhelmed, our bodies and minds react in ways that can include sleep disruption, which can make everything feel even harder. You're not alone in feeling this way, and recognizing what you're experiencing is an important first step. Consider breaking down your tasks into smaller, manageable pieces if possible. Remember to be kind to yourself during this time - you're doing the best you can. If sleep continues to be difficult, some gentle relaxation techniques before bed might help. Deep breathing, limiting screen time, or writing down your worries can sometimes ease an anxious mind. Please remember that if these feelings persist or become too overwhelming, reaching out to a professional for support is a sign of strength, not weakness.",
  "cached": false
}
```

**Video Analysis Response:**
```json
{
  "response": "Feeling: Happy and content\n\nEmotional Signals: smiling, bright tone, raised eyebrows, relaxed posture\n\nWhy: Your facial expressions show consistent smiling with raised cheeks, which are strong indicators of happiness. Your words also express contentment, and your tone sounds bright and positive.\n\nSupportive Guidance:\nIt's wonderful to hear that you're feeling happy! Your positive energy comes through both in your words and your expressions. Moments of contentment and joy are precious, and it's great that you're taking the time to acknowledge and savor these feelings. Remember to hold onto this feeling and revisit it when times get tougher. Happiness is not just about the big moments - it's also about appreciating the small joys in everyday life, which it seems you're doing beautifully.",
  "transcription": "I'm having such a great day today! Everything just feels right.",
  "facial_emotions": "Consistent smile (mouth_smile); Raised cheeks (cheek_squint); Relaxed eye area; Occasional brow raise (surprise/interest)",
  "success": true
}
```

---

## Conclusion

This comprehensive documentation provides a complete overview of the **Emotion Detection AI System**, covering:

✅ **Project Overview**: Purpose, capabilities, and differentiators  
✅ **Objectives**: Goals, use cases, and limitations  
✅ **Architecture**: System design, component interactions, data flow  
✅ **Technologies**: Complete stack with versions and purposes  
✅ **Implementation**: Detailed code structure and logic  
✅ **Working Model**: Step-by-step workflows for all modes  
✅ **Workflow**: User journeys and processing pipelines  
✅ **API Specifications**: Complete endpoint documentation  
✅ **Security & Privacy**: Data handling and protection measures  
✅ **Installation**: Setup instructions and troubleshooting  
✅ **Testing**: Verification procedures and strategies  
✅ **Deployment**: Production deployment guides  
✅ **Future Enhancements**: Planned improvements  

The system represents a modern, privacy-focused approach to emotion detection and mental wellness support, leveraging cutting-edge AI while maintaining user autonomy and safety.

---

**Document Version:** 1.0  
**Last Updated:** January 8, 2026  
**Project Status:** Active Development  
**License:** Educational Use  

**For Questions or Support:**
- Review project README.md
- Check VIDEO_INSTALLATION.md for video setup
- Refer to inline code comments
- Contact project maintainer

---

**Built with 💜 for emotional wellness and mental health support**
