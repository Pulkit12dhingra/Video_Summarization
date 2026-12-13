"""Small, deterministic audio transcription boundary."""

def transcribe_audio(target_file, speech_recognition):
    """Transcribe a WAV-compatible audio file without format-specific loaders."""
    recognizer = speech_recognition.Recognizer()

    with speech_recognition.AudioFile(target_file) as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        audio = recognizer.record(source)

    return recognizer.recognize_google(audio)
