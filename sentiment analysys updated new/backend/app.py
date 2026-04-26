from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
from google.genai import types
from openai import OpenAI
import time
from datetime import datetime, timedelta
import hashlib
import json
import os
import tempfile
import video_processor

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# #region agent log
# Use absolute path for reliability, or relative to current working directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(BASE_DIR, "debug.log")
def log_debug(location, message, data, hypothesis_id=None):
    try:
        with open(LOG_PATH, 'a', encoding='utf-8') as f:
            log_entry = {
                "timestamp": int(time.time() * 1000),
                "location": location,
                "message": message,
                "data": data,
                "sessionId": "debug-session",
                "runId": "run1",
                "hypothesisId": hypothesis_id
            }
            f.write(json.dumps(log_entry) + '\n')
    except: pass
# #endregion

openai.api_key = os.getenv("OPENAI_API_KEY")
# #region agent log
log_debug("app.py:12", "Initializing GenAI client", {"has_api_key": bool(API_KEY), "api_key_length": len(API_KEY) if API_KEY else 0}, "A")
try:
    client = genai.Client(api_key=API_KEY)
    log_debug("app.py:14", "GenAI client created successfully", {"client_type": str(type(client))}, "A")
except Exception as e:
    log_debug("app.py:16", "Failed to create GenAI client", {"error": str(e), "error_type": type(e).__name__}, "E")
# #endregion

# Initialize OpenAI client for Whisper
openai.api_key = os.getenv("OPENAI_API_KEY")
try:
    openai_client = OpenAI(api_key=OPENAI_API_KEY)
    log_debug("app.py:25", "OpenAI client initialized for Whisper transcription", {}, "A")
except Exception as e:
    log_debug("app.py:28", f"OpenAI client initialization failed: {e}", {"error": str(e), "error_type": type(e).__name__}, "E")
    openai_client = None
# #endregion

# Request tracking to prevent duplicates
request_cache = {}
cache_duration = 60  # Cache responses for 60 seconds
last_request_time = None
min_request_interval = 2  # Minimum 2 seconds between requests

def get_request_hash(user_input):
    """Generate a hash for the user input to detect duplicates"""
    return hashlib.md5(user_input.strip().lower().encode()).hexdigest()

def validate_input(user_input):
    """Validate user input before processing"""
    if not user_input or not isinstance(user_input, str):
        return False, "Input is required and must be a string"
    
    user_input = user_input.strip()
    
    if len(user_input) == 0:
        return False, "Input cannot be empty"
    
    if len(user_input) > 5000:  # Reasonable limit
        return False, "Input is too long (max 5000 characters)"
    
    return True, user_input

def create_prompt(user_input, language='English', facial_emotion_data='Not provided'):
    """Create emotion detection and explainability prompt with multilingual and video support"""
    
    # Language-specific output instructions
    if language == 'English':
        output_instruction = "Generate ALL outputs in English only."
    elif language == 'Telugu':
        output_instruction = "Generate ALL outputs in Telugu (తెలుగు) only."
    elif language == 'Hindi':
        output_instruction = "Generate ALL outputs in Hindi (हिंदी) only."
    elif language == 'Mixed':
        output_instruction = "The input may contain multiple languages, but generate ALL outputs in clear, neutral English."
    else:
        output_instruction = "Generate ALL outputs in English only."
    
    prompt = f"""You are an emotion detection and explainability system.

Your task is to analyze the user's text and determine how the person is feeling emotionally at this moment.

LANGUAGE RULE (CRITICAL):
{output_instruction}
Do NOT mix languages in the output.
Do NOT mention language handling or translation.

DO NOT:
- act like a chatbot
- respond conversationally
- provide advice or reassurance
- ask questions
- suggest solutions
- use therapeutic language
- classify emotions as primary or secondary

You MUST:
- detect the emotional state expressed in the text
- allow mixed emotions if present
- identify meaningful emotional signals (phrases or contextual cues, not single words)
- explain why the emotion was detected using those signals
- remain neutral, factual, and concise

Indicator Rules:
- Extract short phrases that clearly contribute to the emotion
- Do NOT extract neutral or isolated words
- Indicators must explain emotional reasoning

After analysis, provide elaborated, practical, and human-like supportive guidance based on the detected emotion and context.

Guidance Rules:
- Acknowledge the emotional situation naturally
- Reflect mixed emotions when present
- Provide realistic, practical guidance similar to how a thoughtful person would respond
- Explain the reasoning behind suggestions in simple language
- Maintain a calm, supportive, and grounded tone
- Responses should be moderately detailed (8–12 sentences in natural paragraphs)
- Avoid sounding instructional or authoritative
- Do not frame suggestions as commands
- Keep focus on perspective, options, and next steps
- If emotion indicates severe distress, shift focus toward emotional reassurance and encourage external support responsibly

Output Format (STRICT - in the specified language):

Feeling: <detected emotion or mixed emotions>
Emotional Signals: <comma-separated meaningful phrases>
Why: <brief explanation linking the signals to the emotion>
Supportive Guidance: <8-12 sentences of elaborated, human-like guidance in natural paragraphs>
"""
    
    # Add facial emotion context if provided
    if facial_emotion_data != 'Not provided':
        prompt += f"""
OPTIONAL VIDEO-DERIVED INPUT:
Facial emotion signals: {facial_emotion_data}

If facial emotion signals are provided, use them as supporting context for emotion detection.
Facial emotion signals are observational and must not override clear emotional meaning expressed in text or speech.
If facial signals and spoken or written content conflict, acknowledge uncertainty rather than forcing a conclusion.
"""
    
    prompt += f"""
User text: {user_input}"""
    return prompt





@app.route('/api/chat', methods=['POST'])
def chat():
    global last_request_time
    
    # #region agent log
    log_debug("app.py:50", "Chat endpoint called", {"method": request.method}, "B")
    # #endregion
    
    try:
        data = request.get_json()
        
        # #region agent log
        log_debug("app.py:54", "Request data received", {"has_data": bool(data), "has_message": bool(data and 'message' in data) if data else False}, "B")
        # #endregion
        
        if not data or 'message' not in data:
            return jsonify({'error': 'Message field is required'}), 400
        
        user_input = data['message']
        selected_language = data.get('language', 'English')  # Get language, default to English
        
        # #region agent log
        log_debug("app.py:59", "User input extracted", {"input_length": len(user_input) if user_input else 0, "language": selected_language}, "B")
        # #endregion
        
        # Validate input
        is_valid, validated_input = validate_input(user_input)
        if not is_valid:
            return jsonify({'error': validated_input}), 400
        
        # Check for duplicate requests (same input within cache duration)
        request_hash = get_request_hash(f"{validated_input}:{selected_language}")  # Include language in hash
        current_time = time.time()
        
        if request_hash in request_cache:
            cached_response, cached_time = request_cache[request_hash]
            if current_time - cached_time < cache_duration:
                return jsonify({
                    'response': cached_response,
                    'cached': True
                }), 200
        
        # Rate limiting: prevent requests too close together
        if last_request_time:
            time_since_last = current_time - last_request_time
            if time_since_last < min_request_interval:
                return jsonify({
                    'error': f'Please wait {min_request_interval - int(time_since_last)} seconds before making another request'
                }), 429
        
        # Create optimized prompt with language
        prompt = create_prompt(validated_input, selected_language)
        
        # #region agent log
        log_debug("app.py:87", "About to call Gemini API", {"model": "gemini-2.5-flash", "prompt_length": len(prompt)}, "A")
        # #endregion
        
        # Call Gemini API
        try:
            # #region agent log
            log_debug("app.py:91", "Calling client.models.generate_content", {"model": "gemini-2.5-flash"}, "A")
            # #endregion
            
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            
            # #region agent log
            log_debug("app.py:96", "API call completed", {"response_type": str(type(response)), "has_text_attr": hasattr(response, 'text')}, "A")
            # #endregion
            
            # #region agent log
            try:
                response_text = response.text.strip()
                log_debug("app.py:96", "Response text extracted", {"text_length": len(response_text)}, "D")
            except AttributeError as attr_err:
                log_debug("app.py:96", "Response.text access failed", {"error": str(attr_err), "response_attrs": dir(response)}, "D")
                raise
            except Exception as text_err:
                log_debug("app.py:96", "Response text extraction error", {"error": str(text_err)}, "D")
                raise
            # #endregion
            
            # Cache the response
            request_cache[request_hash] = (response_text, current_time)
            last_request_time = current_time
            
            # Clean old cache entries (older than cache_duration)
            keys_to_remove = [k for k, (_, t) in request_cache.items() if current_time - t >= cache_duration]
            for k in keys_to_remove:
                del request_cache[k]
            
            return jsonify({
                'response': response_text,
                'cached': False
            }), 200
            
        except Exception as api_error:
            error_message = str(api_error)
            
            # #region agent log
            log_debug("app.py:112", "Gemini API error caught", {"error": error_message, "error_type": str(type(api_error))}, "A")
            log_debug("app.py:112", "Checking error type", {"is_quota_error": 'quota' in error_message.lower() or 'rate limit' in error_message.lower()}, "C")
            # #endregion
            
            if 'quota' in error_message.lower() or 'rate limit' in error_message.lower():
                return jsonify({
                    'error': 'API quota exceeded. Please try again later.'
                }), 429
            else:
                return jsonify({
                    'error': f'API error: {error_message}'
                }), 500
        
    except Exception as e:
        # #region agent log
        log_debug("app.py:123", "General server error", {"error": str(e), "error_type": str(type(e))}, "E")
        # #endregion
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/transcribe', methods=['POST'])
def transcribe_audio():
    """Transcribe audio file using OpenAI Whisper"""
    try:
        # Check if OpenAI client is available
        if openai_client is None:
            return jsonify({'error': 'OpenAI client not initialized. Please add your API key.'}), 500
        
        # Check if audio file is in request
        if 'audio' not in request.files:
            return jsonify({'error': 'No audio file provided'}), 400
        
        audio_file = request.files['audio']
        
        if audio_file.filename == '':
            return jsonify({'error': 'No audio file selected'}), 400
        
        # Validate file size (max 10MB)
        audio_file.seek(0, os.SEEK_END)
        file_size = audio_file.tell()
        audio_file.seek(0)
        
        max_size = 10 * 1024 * 1024  # 10MB
        if file_size > max_size:
            return jsonify({'error': 'Audio file too large (max 10MB)'}), 400
        
        log_debug("app.py:transcribe", "Processing audio file", {"size": file_size}, "A")
        
        # Call Whisper API - Pass file as tuple (filename, file_object, content_type)
        audio_file.seek(0)  # Reset file pointer to beginning
        transcription = openai_client.audio.transcriptions.create(
            model="whisper-1",
            file=(audio_file.filename, audio_file.stream, audio_file.content_type)
        )
        
        transcribed_text = transcription.text
        
        log_debug("app.py:transcribe", "Transcription successful", {"text_length": len(transcribed_text)}, "A")
        
        return jsonify({
            'text': transcribed_text,
            'success': True
        })
        
    except Exception as e:
        log_debug("app.py:transcribe", "Transcription error", {"error": str(e), "error_type": type(e).__name__}, "E")
        return jsonify({'error': f'Transcription failed: {str(e)}'}), 500

@app.route('/api/analyze-video', methods=['POST'])
def analyze_video():
    """Analyze emotion from video with facial and speech data"""
    processor = None
    video_path = None
    
    try:
        # Check if video file is in request
        if 'video' not in request.files:
            return jsonify({'error': 'No video file provided'}), 400
        
        video_file = request.files['video']
        
        if video_file.filename == '':
            return jsonify({'error': 'No video file selected'}), 400
        
        # Get language parameter
        language = request.form.get('language', 'English')
        
        log_debug("app.py:analyze-video", "Video analysis started", {"language": language}, "V")
        
        # Save uploaded video to temporary file
        temp_fd, video_path = tempfile.mkstemp(suffix='.webm')
        os.close(temp_fd)
        video_file.save(video_path)
        
        # Validate video file
        is_valid, error_msg = video_processor.validate_video_file(video_path)
        if not is_valid:
            return jsonify({'error': error_msg}), 400
        
        # Process video
        processor = video_processor.VideoProcessor()
        result = processor.process_video(video_path, language)
        
        if not result['success']:
            return jsonify({'error': result.get('error', 'Video processing failed')}), 500
        
        # Get client-side transcription if available
        client_transcription = request.form.get('transcription', '')
        log_debug("app.py:analyze-video", "Client transcription received", {"text_length": len(client_transcription)}, "V")
        
        transcribed_text = ""
        use_gemini_audio = False
        
        if client_transcription and len(client_transcription.strip()) > 0:
             transcribed_text = client_transcription
             log_debug("app.py:analyze-video", "Using client transcription", {}, "V")
        
        elif result['audio_path'] and os.path.exists(result['audio_path']):
            # Try to transcribe using Whisper API if available
            if openai_client:
                try:
                    with open(result['audio_path'], 'rb') as audio_file:
                        transcription = openai_client.audio.transcriptions.create(
                            model="whisper-1",
                            file=audio_file
                        )
                        transcribed_text = transcription.text
                except Exception as e:
                    log_debug("app.py:analyze-video", "Whisper transcription failed", {"error": str(e)}, "E")
                    transcribed_text = "[Speech content - transcription unavailable - Using Audio Fallback]"
                    use_gemini_audio = True
            else:
                transcribed_text = "[Speech content - transcription unavailable - Using Audio Fallback]"
                use_gemini_audio = True
        
        # Get facial emotion data
        facial_data = result['facial_emotions']
        
        log_debug("app.py:analyze-video", "Video processed", {
            "transcription_length": len(transcribed_text),
            "facial_data": facial_data
        }, "V")
        
        # Create prompt with facial emotion data
        prompt = create_prompt(
            user_input=transcribed_text if transcribed_text else "[No speech detected]",
            language=language,
            facial_emotion_data=facial_data
        )
        
        # Call Gemini API with potential audio fallback
        
        if use_gemini_audio and result['audio_path'] and os.path.exists(result['audio_path']):
             log_debug("app.py:analyze-video", "Using Gemini Audio Fallback", {}, "V")
             try:
                 with open(result['audio_path'], 'rb') as f:
                     audio_bytes = f.read()
                 
                 # Add the text prompt with a specific instruction for audio
                 prompt += "\n\nCRITICAL INSTRUCTION: The user's input/speech is provided in the attached AUDIO file. Please listen to the audio to understand the user's emotion and content, as the text transcription was unavailable."
                 
                 contents = [
                     types.Part.from_text(text=prompt),
                     types.Part.from_bytes(data=audio_bytes, mime_type='audio/wav')
                 ]
                 
                 # Update the transcription text to indicate success
                 transcribed_text = "[Audio processed directly by AI (Speech-to-Text unavailable)]"
             except Exception as e:
                 log_debug("app.py:analyze-video", "Failed to read audio for Gemini", {"error": str(e)}, "E")
                 contents = prompt # Fallback to simple string
        else:
            contents = prompt # Simple string format

        log_debug("app.py:analyze-video", "Calling Gemini with contents", {"content_count": len(contents) if isinstance(contents, list) else 1}, "V")

        response = None
        retry_count = 0
        max_retries = 3
        
        while retry_count < max_retries:
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=contents
                )
                break
            except Exception as e:
                retry_count += 1
                error_str = str(e)
                log_debug("app.py:analyze-video", f"Gemini API attempt {retry_count} failed", {"error": error_str}, "W")
                
                # Check for overload/availability errors
                if "503" in error_str or "429" in error_str:
                    if retry_count == max_retries:
                        log_debug("app.py:analyze-video", "Max retries reached", {}, "E")
                        # If critical failure, return a safe fallback or error that frontend can handle
                        # However, we must raise so the outer try/catch handles it or return standard error
                        raise e 
                    import time
                    time.sleep(1 * retry_count) # Exponential backoff
                else:
                     raise e # Re-raise if it's not a transient error

        response_text = response.text.strip()
        
        log_debug("app.py:analyze-video", "Gemini response received", {
            "response_length": len(response_text),
            "response_preview": response_text[:100]
        }, "V")

        return jsonify({
            'response': response_text,
            'transcription': transcribed_text,
            'facial_emotions': facial_data,
            'success': True
        }), 200
        
    except Exception as e:
        log_debug("app.py:analyze-video", "Video analysis error", {"error": str(e), "error_type": type(e).__name__}, "E")
        return jsonify({'error': f'Video analysis failed: {str(e)}'}), 500
        
    finally:
        # Cleanup temporary files
        if processor:
            processor.cleanup()
        if video_path and os.path.exists(video_path):
            try:
                os.remove(video_path)
            except:
                pass

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)

