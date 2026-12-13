"""Small, deterministic audio transcription boundary."""

import os


def transcribe_audio(target_file, speech_recognition):
    """Transcribe a WAV-compatible audio file without format-specific loaders."""
    recognizer = speech_recognition.Recognizer()

    with speech_recognition.AudioFile(target_file) as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        audio = recognizer.record(source)

    return recognizer.recognize_google(audio)


def save_transcript(transcript, save_filename, directory):
    """Persist a transcript as UTF-8 text, creating its output directory."""
    os.makedirs(directory, exist_ok=True)
    filename = os.path.join(directory, save_filename + ".txt")
    with open(filename, "w", encoding="utf-8") as text_file:
        text_file.write(transcript)
    return filename
