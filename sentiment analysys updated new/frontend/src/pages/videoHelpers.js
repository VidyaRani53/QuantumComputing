/**
 * Video Recording and Upload Helper Functions
 * Handles video input for emotion analysis with facial expression detection
 */

/**
 * Start video recording with both video and audio
 */
import { initializeSpeechRecognition } from './audioHelpers';

let videoRecognition = null;

/**
 * Start video recording with both video and audio
 */
export const startVideoRecording = async (
    setIsRecording,
    setRecordingTime,
    mediaRecorderRef,
    videoChunksRef,
    timerRef,
    setError,
    setTranscribedText = null, // New param
    selectedLanguage = 'English' // New param
) => {
    try {
        // Start Speech Recognition if supported
        if (setTranscribedText) {
            console.log('Initializing video speech recognition...');
            setTranscribedText('');

            videoRecognition = initializeSpeechRecognition(selectedLanguage);

            if (videoRecognition) {
                console.log('Video speech recognition initialized');
                let finalTranscript = '';

                videoRecognition.onresult = (event) => {
                    let interimTranscript = '';
                    for (let i = event.resultIndex; i < event.results.length; i++) {
                        const transcript = event.results[i][0].transcript;
                        if (event.results[i].isFinal) {
                            finalTranscript += transcript + ' ';
                            console.log('Final transcript:', finalTranscript);
                        } else {
                            interimTranscript += transcript;
                        }
                    }
                    const fullText = finalTranscript + interimTranscript;
                    setTranscribedText(fullText);
                };

                videoRecognition.onerror = (event) => {
                    console.error('Video speech recognition error:', event.error);
                };

                videoRecognition.onstart = () => {
                    console.log('Video speech recognition started');
                };

                try {
                    videoRecognition.start();
                } catch (e) {
                    console.error("Failed to start speech recognition", e);
                }
            } else {
                console.log('Speech recognition not supported or initialization failed');
            }
        }

        // Request camera and microphone access
        const stream = await navigator.mediaDevices.getUserMedia({
            video: {
                width: { ideal: 1280 },
                height: { ideal: 720 },
                facingMode: 'user'
            },
            audio: true
        });

        videoChunksRef.current = [];
        const mediaRecorder = new MediaRecorder(stream, {
            mimeType: 'video/webm;codecs=vp8,opus'
        });
        mediaRecorderRef.current = mediaRecorder;

        mediaRecorder.ondataavailable = (event) => {
            if (event.data.size > 0) {
                videoChunksRef.current.push(event.data);
            }
        };

        mediaRecorder.start();
        setIsRecording(true);
        setRecordingTime(0);

        // Start timer
        timerRef.current = setInterval(() => {
            setRecordingTime(prev => prev + 1);
        }, 1000);

        return { success: true, stream };

    } catch (err) {
        console.error('Error starting video recording:', err);

        let errorMessage = 'Unable to access camera/microphone. ';

        if (err.name === 'NotAllowedError') {
            errorMessage = 'Camera/microphone access denied. Please grant permission and try again.';
        } else if (err.name === 'NotFoundError') {
            errorMessage = 'No camera/microphone found. Please connect a device.';
        } else if (err.name === 'NotReadableError') {
            errorMessage = 'Camera/microphone is busy. Please close other applications using it.';
        } else {
            errorMessage += err.message || 'Please check your device settings.';
        }

        setError(errorMessage);
        return { success: false, error: errorMessage };
    }
};

/**
 * Stop video recording
 */
export const stopVideoRecording = (setIsRecording, setVideoBlob, mediaRecorderRef, videoChunksRef, timerRef) => {
    return new Promise((resolve) => {
        // Stop speech recognition
        if (videoRecognition) {
            try {
                videoRecognition.stop();
            } catch (e) {
                // Ignore if already stopped
            }
            videoRecognition = null;
        }

        if (mediaRecorderRef.current && mediaRecorderRef.current.state !== 'inactive') {
            mediaRecorderRef.current.onstop = () => {
                const videoBlob = new Blob(videoChunksRef.current, { type: 'video/webm' });
                setVideoBlob(videoBlob);
                setIsRecording(false);
                clearInterval(timerRef.current);

                // Stop all tracks
                mediaRecorderRef.current.stream.getTracks().forEach(track => track.stop());

                resolve(videoBlob);
            };

            mediaRecorderRef.current.stop();
        }
    });
};

/**
 * Upload and analyze video
 */
export const analyzeVideo = async (videoBlob, language, setIsProcessing, setError, transcription = '') => {
    setIsProcessing(true);
    setError('');

    try {
        const formData = new FormData();
        formData.append('video', videoBlob, 'recording.webm');
        formData.append('language', language);
        if (transcription) {
            formData.append('transcription', transcription);
        }

        const response = await fetch('/api/analyze-video', {
            method: 'POST',
            body: formData
        });

        const contentType = response.headers.get("content-type");
        if (contentType && contentType.indexOf("application/json") !== -1) {
             const data = await response.json();
             if (!response.ok) {
                throw new Error(data.error || `Server Error: ${response.status}`);
             }
             setIsProcessing(false);
             return data;
        } else {
            // Handle non-JSON response (e.g., Proxy Error HTML)
            const textHTML = await response.text();
             // Extract title from HTML if possible for better error message
            let errorMessage = `Server returned ${response.status} ${response.statusText}.`;
            const titleMatch = textHTML.match(/<title>(.*?)<\/title>/i);
            if (titleMatch) {
                errorMessage += ` (${titleMatch[1]})`;
            }
            throw new Error(errorMessage);
        }

    } catch (err) {
        setError(err.message || 'Video analysis failed. Please try again.');
        setIsProcessing(false);
        throw err;
    }
};

/**
 * Validate video file before upload
 */
export const validateVideoFile = (file) => {
    // Check file type
    const validTypes = ['video/webm', 'video/mp4', 'video/quicktime'];
    if (!validTypes.includes(file.type)) {
        return {
            valid: false,
            error: 'Invalid video format. Please use WebM or MP4.'
        };
    }

    // Check file size (max 50MB)
    const maxSize = 50 * 1024 * 1024;
    if (file.size > maxSize) {
        return {
            valid: false,
            error: 'Video file too large (max 50MB).'
        };
    }

    return { valid: true };
};

/**
 * Format recording time (MM:SS)
 */
export const formatVideoTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
};
