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
        
        # Call Whisper API
        transcription = openai_client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file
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


if __name__ == '__main__':
    app.run(debug=True, port=5000)
