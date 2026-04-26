import React, { useState, useRef, useEffect } from 'react';
import './ChatPage.css';
import './audioStyles.css';
import './videoStyles.css';
import { startRecordingWithSpeech, stopRecordingWithSpeech, formatTime, checkMicrophonePermission, requestMicrophonePermission, getBrowserInstructions } from './audioHelpers';
import { startVideoRecording, stopVideoRecording, analyzeVideo, validateVideoFile, formatVideoTime } from './videoHelpers';

function ChatPage() {
    const [userInput, setUserInput] = useState('');
    const [selectedLanguage, setSelectedLanguage] = useState('English');
    const [inputMode, setInputMode] = useState('text'); // 'text', 'audio', or 'video'
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    // Audio recording states
    const [isRecording, setIsRecording] = useState(false);
    const [isTranscribing, setIsTranscribing] = useState(false);
    const [audioBlob, setAudioBlob] = useState(null);
    const [transcribedText, setTranscribedText] = useState('');
    const [recordingTime, setRecordingTime] = useState(0);
    const [micPermissionStatus, setMicPermissionStatus] = useState('prompt'); // 'prompt', 'granted', 'denied'

    // Video recording states
    const [videoMode, setVideoMode] = useState('record'); // 'record' or 'upload'
    const [isRecordingVideo, setIsRecordingVideo] = useState(false);
    const [videoBlob, setVideoBlob] = useState(null);
    const [videoRecordingTime, setVideoRecordingTime] = useState(0);
    const [isProcessingVideo, setIsProcessingVideo] = useState(false);
    const [videoTranscription, setVideoTranscription] = useState('');
    const [facialEmotions, setFacialEmotions] = useState('');
    const videoPreviewRef = useRef(null);

    // Analysis results
    const [hasAnalyzed, setHasAnalyzed] = useState(false);
    const [analysisInput, setAnalysisInput] = useState('');
    const [detectedEmotion, setDetectedEmotion] = useState('');
    const [explanation, setExplanation] = useState('');
    const [emotionalSignals, setEmotionalSignals] = useState([]);
    const [suggestions, setSuggestions] = useState('');

    const textareaRef = useRef(null);
    const mediaRecorderRef = useRef(null);
    const audioChunksRef = useRef([]);
    const videoChunksRef = useRef([]); // Added for video recording
    const timerRef = useRef(null);

    useEffect(() => {
        setTimeout(() => {
            textareaRef.current?.focus();
        }, 500);
    }, []);

    // Clear error after 4 seconds
    useEffect(() => {
        if (error) {
            const timer = setTimeout(() => setError(''), 4000);
            return () => clearTimeout(timer);
        }
    }, [error]);

    // Check microphone permission when switching to audio mode
    useEffect(() => {
        if (inputMode === 'audio') {
            checkMicrophonePermission().then(status => {
                setMicPermissionStatus(status);
            });
        } else {
            // Reset permission status when switching away from audio mode
            setMicPermissionStatus('prompt');
        }
    }, [inputMode]);

    const handleRequestPermission = async () => {
        setError('');
        const status = await requestMicrophonePermission(setError);
        setMicPermissionStatus(status);
    };

    // Video Preview Handling: Update src whenever videoBlob changes
    useEffect(() => {
        if (videoBlob && videoPreviewRef.current) {
            console.log('Setting video preview source', videoBlob);
            videoPreviewRef.current.src = URL.createObjectURL(videoBlob);
            // Optional: Auto-play or showing controls is handled by the video tag attributes or here
            // videoPreviewRef.current.play().catch(e => console.log('Auto-play prevented:', e));
        }
    }, [videoBlob]);


    const handleAnalyze = async () => {
        if (!userInput.trim() || loading) return;

        const textToAnalyze = userInput.trim();
        setError('');
        setLoading(true);
        setHasAnalyzed(false);

        try {
            const res = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: textToAnalyze,
                    language: selectedLanguage
                }),
            });

            const data = await res.json();

            if (!res.ok) {
                throw new Error(data.error || 'Unable to analyze. Please try again.');
            }

            // Parse the response
            const response = data.response;

            // Clean markdown formatting (bolding) for easier regex matching
            const cleanResponse = response.replace(/\*\*/g, '').replace(/__/g, '');

            // Extract Feeling, Emotional Signals, Why, and Supportive Guidance from response
            const feelingMatch = cleanResponse.match(/Feeling:\s*(.+?)(?:\n|$)/i);
            const signalsMatch = cleanResponse.match(/Emotional Signals:\s*(.+?)(?:\n|$)/i);
            const whyMatch = cleanResponse.match(/Why:\s*(.+?)(?:\nSupportive Guidance:|$)/is);
            const guidanceMatch = cleanResponse.match(/Supportive Guidance:\s*(.+?)$/is);

            const emotion = feelingMatch ? feelingMatch[1].trim() : 'Unable to detect';
            const signals = signalsMatch ? signalsMatch[1].trim() : '';
            const why = whyMatch ? whyMatch[1].trim() : response;
            const guidanceText = guidanceMatch ? guidanceMatch[1].trim() : '';

            // Parse signals into array of phrases
            const signalPhrases = signals ? signals.split(',').map(s => s.trim()).filter(s => s.length > 0) : [];

            setAnalysisInput(textToAnalyze);
            setDetectedEmotion(emotion);
            setExplanation(why);
            setEmotionalSignals(signalPhrases);
            setSuggestions(guidanceText); // Store as text, not array
            setHasAnalyzed(true);

        } catch (err) {
            setError(err.message || 'Analysis failed. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    const handleReset = () => {
        setUserInput('');
        setHasAnalyzed(false);
        setAnalysisInput('');
        setDetectedEmotion('');
        setExplanation('');
        setEmotionalSignals([]);
        setSuggestions('');
        setError('');
        textareaRef.current?.focus();
    };

    // Video handlers
    const handleVideoRecord = async () => {
        const result = await startVideoRecording(
            setIsRecordingVideo,
            setVideoRecordingTime,
            mediaRecorderRef,
            videoChunksRef, // Use the persistent ref
            timerRef,
            setError,
            setVideoTranscription,
            selectedLanguage
        );

        if (result.success && videoPreviewRef.current) {
            videoPreviewRef.current.srcObject = result.stream;
            videoPreviewRef.current.muted = true; // Avoid feedback loop
            videoPreviewRef.current.play();
        }
    };

    const handleVideoStop = async () => {
        const videoBlob = await stopVideoRecording(
            setIsRecordingVideo,
            setVideoBlob,
            mediaRecorderRef,
            videoChunksRef, // Use the persistent ref
            timerRef
        );

        if (videoPreviewRef.current && videoBlob) {
            // videoPreviewRef.current.src = URL.createObjectURL(videoBlob); // Handled by useEffect
            videoPreviewRef.current.muted = false; // Unmute for playback
            videoPreviewRef.current.controls = true;
        }
    };

    const handleVideoUpload = (event) => {
        const file = event.target.files[0];
        if (!file) return;

        const validation = validateVideoFile(file);
        if (!validation.valid) {
            setError(validation.error);
            return;
        }

        setVideoBlob(file);
        if (videoPreviewRef.current) {
            videoPreviewRef.current.src = URL.createObjectURL(file);
        }
    };

    const handleVideoAnalyze = async () => {
        if (!videoBlob) {
            setError('No video to analyze');
            return;
        }

        try {
            console.log('Starting video analysis with debug logging...');
            const result = await analyzeVideo(videoBlob, selectedLanguage, setIsProcessingVideo, setError, videoTranscription);
            console.log('Raw video analysis result:', result);

            if (result.success) {
                // Store video-specific data
                setVideoTranscription(result.transcription);
                setFacialEmotions(result.facial_emotions);

                // Parse and set analysis results (same as text/audio)
                const response = result.response;
                console.log('Parsing response text:', response);

                // Clean markdown formatting (bolding) for easier regex matching
                const cleanResponse = response.replace(/\*\*/g, '').replace(/__/g, '');

                const feelingMatch = cleanResponse.match(/Feeling:\s*(.+?)(?:\n|$)/i);
                const signalsMatch = cleanResponse.match(/Emotional Signals:\s*(.+?)(?:\n|$)/i);
                const whyMatch = cleanResponse.match(/Why:\s*(.+?)(?:\nSupportive Guidance:|$)/is);
                const guidanceMatch = cleanResponse.match(/Supportive Guidance:\s*(.+?)$/is);

                console.log('Matches:', {
                    feeling: feelingMatch,
                    signals: signalsMatch,
                    why: whyMatch,
                    guidance: guidanceMatch
                });

                const emotion = feelingMatch ? feelingMatch[1].trim() : 'Unable to detect';
                const signals = signalsMatch ? signalsMatch[1].trim() : '';
                const why = whyMatch ? whyMatch[1].trim() : response;
                const guidanceText = guidanceMatch ? guidanceMatch[1].trim() : '';

                const signalPhrases = signals ? signals.split(',').map(s => s.trim()).filter(s => s.length > 0) : [];

                setAnalysisInput(result.transcription || '[Video analysis]');
                setDetectedEmotion(emotion);
                setExplanation(why);
                setEmotionalSignals(signalPhrases);
                setSuggestions(guidanceText);
                setHasAnalyzed(true);
            }
        } catch (err) {
            console.error('Video analysis error:', err);
            setError('Video analysis error: ' + err.message);
        }
    };

    return (
        <div className="emotion-page">
            <div className="analysis-container">
                {/* Header */}
                <header className="analysis-header">
                    <div className="status-badge">
                        <span className="status-dot"></span>
                        <span>Emotion Detector</span>
                    </div>
                    <h1>Emotion Analysis</h1>
                    <p className="header-subtitle">Analyze text to detect emotional state with AI-powered insights</p>
                </header>

                {/* Input Section */}
                <div className="input-section">
                    <div className="language-selector-row">
                        <label htmlFor="language-select" className="language-label">
                            Select Language
                        </label>
                        <select
                            id="language-select"
                            value={selectedLanguage}
                            onChange={(e) => setSelectedLanguage(e.target.value)}
                            className="language-dropdown"
                            disabled={loading}
                        >
                            <option value="English">English</option>
                            <option value="Telugu">Telugu (తెలుగు)</option>
                            <option value="Hindi">Hindi (हिंदी)</option>
                            <option value="Mixed">Mixed Languages</option>
                        </select>
                    </div>

                    {/* Input Mode Selector */}
                    <div className="input-mode-selector">
                        <label className="mode-label">Input Mode:</label>
                        <div className="mode-options">
                            <label className={`mode-option ${inputMode === 'text' ? 'active' : ''}`}>
                                <input
                                    type="radio"
                                    name="inputMode"
                                    value="text"
                                    checked={inputMode === 'text'}
                                    onChange={(e) => setInputMode(e.target.value)}
                                    disabled={loading || isRecording}
                                />
                                <span className="mode-icon">📝</span>
                                <span className="mode-text">Text</span>
                            </label>
                            <label className={`mode-option ${inputMode === 'audio' ? 'active' : ''}`}>
                                <input
                                    type="radio"
                                    name="inputMode"
                                    value="audio"
                                    checked={inputMode === 'audio'}
                                    onChange={(e) => setInputMode(e.target.value)}
                                    disabled={loading || isRecording}
                                />
                                <span className="mode-icon">🎤</span>
                                <span className="mode-text">Audio</span>
                            </label>
                            <label className={`mode-option ${inputMode === 'video' ? 'active' : ''}`}>
                                <input
                                    type="radio"
                                    name="inputMode"
                                    value="video"
                                    checked={inputMode === 'video'}
                                    onChange={(e) => setInputMode(e.target.value)}
                                    disabled={loading || isRecording || isRecordingVideo}
                                />
                                <span className="mode-icon">📹</span>
                                <span className="mode-text">Video</span>
                            </label>
                        </div>
                    </div>


                    {/* Text Mode */}
                    {inputMode === 'text' && (
                        <>
                            <label htmlFor="emotion-input" className="input-label">
                                Enter your text for analysis
                            </label>
                            <textarea
                                ref={textareaRef}
                                id="emotion-input"
                                value={userInput}
                                onChange={(e) => {
                                    setUserInput(e.target.value);
                                    if (error) setError('');
                                }}
                                placeholder="Type or paste your text here... (e.g., 'I had an exam tomorrow but I did not prepare')"
                                disabled={loading}
                                className="analysis-textarea"
                                rows="6"
                            />

                            <div className="button-group">
                                <button
                                    onClick={handleAnalyze}
                                    disabled={loading || !userInput.trim()}
                                    className="analyze-button"
                                >
                                    {loading ? (
                                        <>
                                            <span className="loading-spinner"></span>
                                            Analyzing...
                                        </>
                                    ) : (
                                        <>
                                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                                                <circle cx="12" cy="12" r="10"></circle>
                                                <path d="M12 16v-4"></path>
                                                <path d="M12 8h.01"></path>
                                            </svg>
                                            Analyze Emotion
                                        </>
                                    )}
                                </button>

                                {hasAnalyzed && (
                                    <button onClick={handleReset} className="reset-button">
                                        New Analysis
                                    </button>
                                )}
                            </div>
                        </>
                    )}

                    {/* Audio Mode */}
                    {inputMode === 'audio' && (
                        <>
                            {/* Audio Recording Interface */}
                            <label className="input-label">Record your voice</label>

                            <div className="audio-recorder">
                                {!audioBlob ? (
                                    <div className="recording-controls">
                                        {micPermissionStatus === 'granted' && (
                                            <div className="permission-granted-badge">
                                                <span>✅</span>
                                                <span>Microphone Ready</span>
                                            </div>
                                        )}
                                        {!isRecording ? (
                                            <button
                                                onClick={async () => {
                                                    // Start recording with real-time speech recognition
                                                    const result = await startRecordingWithSpeech(
                                                        setIsRecording,
                                                        setRecordingTime,
                                                        mediaRecorderRef,
                                                        audioChunksRef,
                                                        timerRef,
                                                        setError,
                                                        selectedLanguage,
                                                        setTranscribedText
                                                    );
                                                    if (result === 'granted') {
                                                        setMicPermissionStatus('granted');
                                                    }
                                                }}
                                                className="record-button"
                                                disabled={loading}
                                            >
                                                <span className="record-icon">🎤</span>
                                                <span>Start Recording</span>
                                            </button>
                                        ) : (
                                            <div className="recording-active">
                                                <div className="recording-indicator">
                                                    <span className="pulse-dot"></span>
                                                    <span>Recording: {formatTime(recordingTime)}</span>
                                                </div>
                                                <button
                                                    onClick={() => stopRecordingWithSpeech(setIsRecording, setAudioBlob, mediaRecorderRef, audioChunksRef, timerRef)}
                                                    className="stop-button"
                                                >
                                                    <span>⏹</span>
                                                    <span>Stop Recording</span>
                                                </button>
                                            </div>
                                        )}
                                    </div>
                                ) : (
                                    <div className="audio-preview">
                                        <div className="audio-info">
                                            <span>✅ Recording complete</span>
                                            <audio controls src={URL.createObjectURL(audioBlob)} className="audio-player" />
                                        </div>

                                        <div className="transcribed-result">
                                            <h4>Transcribed Text:</h4>
                                            <div className="transcribed-text-box">
                                                {transcribedText || 'No speech detected. Please try again.'}
                                            </div>
                                            <div className="button-group">
                                                <button
                                                    onClick={() => {
                                                        setUserInput(transcribedText);
                                                        handleAnalyze();
                                                    }}
                                                    disabled={loading || !transcribedText}
                                                    className="analyze-button"
                                                >
                                                    {loading ? (
                                                        <>
                                                            <span className="loading-spinner"></span>
                                                            Analyzing...
                                                        </>
                                                    ) : (
                                                        <>
                                                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                                                                <circle cx="12" cy="12" r="10"></circle>
                                                                <path d="M12 16v-4"></path>
                                                                <path d="M12 8h.01"></path>
                                                            </svg>
                                                            Analyze Emotion
                                                        </>
                                                    )}
                                                </button>
                                                <button
                                                    onClick={() => {
                                                        setAudioBlob(null);
                                                        setTranscribedText('');
                                                        setRecordingTime(0);
                                                    }}
                                                    className="reset-button"
                                                    disabled={loading}
                                                >
                                                    New Recording
                                                </button>
                                            </div>
                                        </div>
                                    </div>
                                )
                                }
                            </div>
                        </>
                    )}

                    {/* Video Mode */}
                    {inputMode === 'video' && (
                        <div className="video-input-section">
                            {/* Video Mode Selector */}
                            <div className="video-mode-selector">
                                <button
                                    className={`video-mode-button ${videoMode === 'record' ? 'active' : ''}`}
                                    onClick={() => setVideoMode('record')}
                                    disabled={isProcessingVideo}
                                >
                                    📹 Record Video
                                </button>
                                <button
                                    className={`video-mode-button ${videoMode === 'upload' ? 'active' : ''}`}
                                    onClick={() => setVideoMode('upload')}
                                    disabled={isProcessingVideo}
                                >
                                    📁 Upload Video
                                </button>
                            </div>

                            {/* Video Recording */}
                            {videoMode === 'record' && !videoBlob && (
                                <div className="video-recorder">
                                    <div className="video-preview-container">
                                        <video
                                            ref={videoPreviewRef}
                                            autoPlay
                                            muted
                                            playsInline
                                            className="video-preview"
                                        />
                                        {isRecordingVideo && (
                                            <div className="video-recording-indicator">
                                                <div className="recording-pulse"></div>
                                                REC {formatVideoTime(videoRecordingTime)}
                                            </div>
                                        )}
                                    </div>
                                    <div className="video-controls">
                                        {!isRecordingVideo ? (
                                            <button
                                                onClick={handleVideoRecord}
                                                className="video-record-button"
                                                disabled={isProcessingVideo}
                                            >
                                                📹 Start Recording
                                            </button>
                                        ) : (
                                            <button
                                                onClick={handleVideoStop}
                                                className="video-stop-button"
                                            >
                                                ⏹ Stop Recording
                                            </button>
                                        )}
                                    </div>
                                </div>
                            )}

                            {/* Video Upload */}
                            {videoMode === 'upload' && !videoBlob && (
                                <div className="video-uploader" onClick={() => document.getElementById('video-file-input').click()}>
                                    <div className="video-upload-icon">📹</div>
                                    <div className="video-upload-text">Click to upload video</div>
                                    <div className="video-upload-hint">WebM or MP4 format, max 50MB</div>
                                    <input
                                        id="video-file-input"
                                        type="file"
                                        accept="video/webm,video/mp4,video/quicktime"
                                        onChange={handleVideoUpload}
                                        className="video-file-input"
                                    />
                                </div>
                            )}

                            {/* Video Preview & Analysis */}
                            {videoBlob && !isProcessingVideo && (
                                <div className="video-preview-section">
                                    <div className="video-preview-title">✅ Video Ready</div>
                                    <video
                                        ref={videoPreviewRef}
                                        controls
                                        className="video-preview-player"
                                    />
                                    <div className="video-controls">
                                        <button
                                            onClick={handleVideoAnalyze}
                                            className="video-analyze-button"
                                            disabled={isProcessingVideo}
                                        >
                                            {isProcessingVideo ? (
                                                <>
                                                    <span className="loading-spinner"></span>
                                                    Analyzing...
                                                </>
                                            ) : (
                                                <>
                                                    🧠 Analyze Video
                                                </>
                                            )}
                                        </button>
                                        <button
                                            onClick={() => {
                                                setVideoBlob(null);
                                                setVideoTranscription('');
                                                setFacialEmotions('');
                                                setVideoRecordingTime(0);
                                            }}
                                            className="reset-button"
                                        >
                                            New Video
                                        </button>
                                    </div>
                                </div>
                            )}

                            {/* Processing Indicator */}
                            {isProcessingVideo && (
                                <div className="video-processing-indicator">
                                    <div className="video-spinner"></div>
                                    <div className="video-processing-text">Analyzing video...</div>
                                    <div className="video-processing-hint">Extracting speech and facial emotions</div>
                                </div>
                            )}
                        </div>
                    )}
                </div>

                {/* Error Display */}
                {error && (
                    <div className="error-message">
                        {error}
                    </div>
                )}

                {/* Results Section */}
                {hasAnalyzed && (
                    <div className="results-section">
                        <h2 className="results-title">Analysis Results</h2>

                        {/* Input Display */}
                        <div className="result-card input-card">
                            <h3 className="card-title">Your Input</h3>
                            <div className="input-text">
                                {analysisInput}
                            </div>
                        </div>

                        {/* Emotional Signals */}
                        {emotionalSignals.length > 0 && (
                            <div className="result-card signals-card">
                                <h3 className="card-title">Emotional Signals Detected</h3>
                                <div className="signal-list">
                                    {emotionalSignals.map((signal, idx) => (
                                        <div key={idx} className="signal-item">
                                            <span className="signal-bullet">•</span>
                                            <span className="signal-text">{signal}</span>
                                        </div>
                                    ))}
                                </div>
                            </div>
                        )}

                        {/* Detected Emotion */}
                        <div className="result-card emotion-card">
                            <h3 className="card-title">Detected Emotion</h3>
                            <div className="emotion-display">
                                {detectedEmotion}
                            </div>
                        </div>

                        {/* Explanation */}
                        <div className="result-card explanation-card">
                            <h3 className="card-title">Why This Emotion?</h3>
                            <p className="explanation-text">
                                {explanation}
                            </p>
                        </div>

                        {/* Supportive Guidance */}
                        {suggestions && (
                            <div className="result-card guidance-card">
                                <h3 className="card-title">Supportive Guidance</h3>
                                <p className="guidance-text">
                                    {suggestions}
                                </p>
                            </div>
                        )}
                    </div>
                )}

                {/* Initial State */}
                {!hasAnalyzed && !loading && (
                    <div className="empty-state">
                        <div className="empty-icon">🧠</div>
                        <p>Enter text above to begin emotional analysis</p>
                    </div>
                )}
            </div>
        </div>
    );
}

export default ChatPage;
