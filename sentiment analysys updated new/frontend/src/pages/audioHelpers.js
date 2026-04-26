// Audio recording functions for ChatPage

// Check microphone permission status
export const checkMicrophonePermission = async () => {
    try {
        if (!navigator.permissions) {
            // Permissions API not supported
            return 'prompt';
        }

        const result = await navigator.permissions.query({ name: 'microphone' });
        return result.state; // 'granted', 'denied', or 'prompt'
    } catch (err) {
        console.log('Permissions API not fully supported, will request on use');
        return 'prompt';
    }
};

// Request microphone permission
export const requestMicrophonePermission = async (setError) => {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        // Stop the stream immediately, we just wanted to request permission
        stream.getTracks().forEach(track => track.stop());
        return 'granted';
    } catch (err) {
        console.error('Error requesting microphone permission:', err);

        let errorMessage = 'Microphone access denied. ';

        if (err.name === 'NotAllowedError') {
            errorMessage += 'Please click the camera/microphone icon in your browser\'s address bar to allow access.';
        } else if (err.name === 'NotFoundError') {
            errorMessage += 'No microphone device found. Please connect a microphone.';
        } else if (err.name === 'NotReadableError') {
            errorMessage += 'Microphone is already in use by another application.';
        } else {
            errorMessage += 'Please check your browser settings and try again.';
        }

        if (setError) {
            setError(errorMessage);
        }

        return 'denied';
    }
};

// Get browser-specific instructions
export const getBrowserInstructions = () => {
    const userAgent = navigator.userAgent.toLowerCase();

    if (userAgent.includes('chrome') && !userAgent.includes('edg')) {
        return 'Chrome: Click the camera icon in the address bar, then select "Always allow" for microphone access.';
    } else if (userAgent.includes('firefox')) {
        return 'Firefox: Click the microphone icon in the address bar, then remove the block and reload the page.';
    } else if (userAgent.includes('edg')) {
        return 'Edge: Click the lock icon in the address bar, then change microphone permissions to "Allow".';
    } else if (userAgent.includes('safari')) {
        return 'Safari: Go to Safari > Settings > Websites > Microphone, and allow access for this site.';
    } else {
        return 'Click the lock or camera icon in your browser\'s address bar to manage microphone permissions.';
    }
};

// Start recording audio
export const startRecording = async (setIsRecording, setRecordingTime, mediaRecorderRef, audioChunksRef, timerRef, setError) => {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });

        audioChunksRef.current = [];
        const mediaRecorder = new MediaRecorder(stream);
        mediaRecorderRef.current = mediaRecorder;

        mediaRecorder.ondataavailable = (event) => {
            if (event.data.size > 0) {
                audioChunksRef.current.push(event.data);
            }
        };

        mediaRecorder.start();
        setIsRecording(true);
        setRecordingTime(0);

        // Start timer
        timerRef.current = setInterval(() => {
            setRecordingTime(prev => prev + 1);
        }, 1000);

        return 'granted'; // Return success status

    } catch (err) {
        console.error('Error accessing microphone:', err);

        let errorMessage = 'Unable to access microphone. ';

        if (err.name === 'NotAllowedError') {
            errorMessage = 'Microphone access denied. Please grant permission and try again.';
        } else if (err.name === 'NotFoundError') {
            errorMessage = 'No microphone found. Please connect a microphone device.';
        } else if (err.name === 'NotReadableError') {
            errorMessage = 'Microphone is busy. Please close other applications using it.';
        } else {
            errorMessage += err.message || 'Please check your microphone settings.';
        }

        setError(errorMessage);
        return 'denied'; // Return denied status
    }
};

// Stop recording audio
export const stopRecording = (setIsRecording, setAudioBlob, mediaRecorderRef, audioChunksRef, timerRef) => {
    return new Promise((resolve) => {
        if (mediaRecorderRef.current && mediaRecorderRef.current.state !== 'inactive') {
            mediaRecorderRef.current.onstop = () => {
                const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' });
                setAudioBlob(audioBlob);
                setIsRecording(false);
                clearInterval(timerRef.current);

                // Stop all tracks
                mediaRecorderRef.current.stream.getTracks().forEach(track => track.stop());

                resolve(audioBlob);
            };

            mediaRecorderRef.current.stop();
        }
    });
};

// Initialize speech recognition
let recognition = null;

export const initializeSpeechRecognition = (language = 'English') => {
    // Check if browser supports speech recognition
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        return null;
    }

    recognition = new SpeechRecognition();

    // Configure recognition based on selected language
    const languageMap = {
        'English': 'en-US',
        'Telugu': 'te-IN',
        'Hindi': 'hi-IN',
        'Mixed': 'en-US'  // Default to English for mixed
    };

    recognition.lang = languageMap[language] || 'en-US';
    recognition.continuous = true;
    recognition.interimResults = true;
    recognition.maxAlternatives = 1;

    return recognition;
};

// Start recording with real-time speech recognition
export const startRecordingWithSpeech = async (
    setIsRecording,
    setRecordingTime,
    mediaRecorderRef,
    audioChunksRef,
    timerRef,
    setError,
    selectedLanguage,
    setTranscribedText
) => {
    try {
        // Initialize speech recognition
        recognition = initializeSpeechRecognition(selectedLanguage);

        if (!recognition) {
            setError('Speech recognition is not supported in your browser. Please use Chrome, Edge, or Safari.');
            return 'denied';
        }

        // Get microphone access for audio recording (optional, for playback)
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });

        audioChunksRef.current = [];
        const mediaRecorder = new MediaRecorder(stream);
        mediaRecorderRef.current = mediaRecorder;

        mediaRecorder.ondataavailable = (event) => {
            if (event.data.size > 0) {
                audioChunksRef.current.push(event.data);
            }
        };

        mediaRecorder.start();

        // Start speech recognition
        recognition.onresult = (event) => {
            let interimTranscript = '';
            let finalTranscript = '';

            for (let i = event.resultIndex; i < event.results.length; i++) {
                const transcript = event.results[i][0].transcript;
                if (event.results[i].isFinal) {
                    finalTranscript += transcript + ' ';
                } else {
                    interimTranscript += transcript;
                }
            }

            // Update the transcribed text state immediately
            if (finalTranscript) {
                setTranscribedText((prev) => (prev + finalTranscript).trim());
            }
        };

        recognition.onerror = (event) => {
            console.error('Speech recognition error:', event.error);
            if (event.error !== 'aborted' && event.error !== 'no-speech') {
                setError(`Speech recognition error: ${event.error}`);
            }
        };

        recognition.onstart = () => {
            console.log('Speech recognition started');
        };

        recognition.onend = () => {
            // Recognition stopped
            console.log('Speech recognition ended');
        };

        recognition.start();

        setIsRecording(true);
        setRecordingTime(0);
        setTranscribedText(''); // Clear previous text

        // Start timer
        timerRef.current = setInterval(() => {
            setRecordingTime(prev => prev + 1);
        }, 1000);

        return 'granted';

    } catch (err) {
        console.error('Error accessing microphone:', err);

        let errorMessage = 'Unable to access microphone. ';

        if (err.name === 'NotAllowedError') {
            errorMessage = 'Microphone access denied. Please grant permission and try again.';
        } else if (err.name === 'NotFoundError') {
            errorMessage = 'No microphone found. Please connect a microphone device.';
        } else if (err.name === 'NotReadableError') {
            errorMessage = 'Microphone is busy. Please close other applications using it.';
        } else {
            errorMessage += err.message || 'Please check your microphone settings.';
        }

        setError(errorMessage);
        return 'denied';
    }
};

// Stop recording and speech recognition
export const stopRecordingWithSpeech = (setIsRecording, setAudioBlob, mediaRecorderRef, audioChunksRef, timerRef) => {
    return new Promise((resolve) => {
        // Stop speech recognition
        if (recognition) {
            recognition.stop();
        }

        if (mediaRecorderRef.current && mediaRecorderRef.current.state !== 'inactive') {
            mediaRecorderRef.current.onstop = () => {
                const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' });
                setAudioBlob(audioBlob);
                setIsRecording(false);
                clearInterval(timerRef.current);

                // Stop all tracks
                mediaRecorderRef.current.stream.getTracks().forEach(track => track.stop());

                resolve(audioBlob);
            };

            mediaRecorderRef.current.stop();
        }
    });
};

// Format recording time
export const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
};
