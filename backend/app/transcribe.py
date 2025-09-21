from faster_whisper import WhisperModel

# Load Whisper model once (change "base" → "small", "medium", "large" as needed)
model = WhisperModel("base")

def transcribe_audio(file_path: str) -> str:
    """
    Transcribe an audio/video file into text using Faster Whisper.
    """
    try:
        segments, info = model.transcribe(file_path)
        transcript = " ".join([segment.text for segment in segments])
        return transcript
    except Exception as e:
        raise RuntimeError(f"Transcription failed: {str(e)}")
