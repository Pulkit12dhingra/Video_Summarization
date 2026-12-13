import tempfile
import unittest
from pathlib import Path

from utils.transcription import save_transcript, transcribe_audio


class FakeSource:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        return False


class FakeRecognizer:
    def __init__(self, events):
        self.events = events

    def adjust_for_ambient_noise(self, source, duration):
        self.events.append(("noise", source, duration))

    def record(self, source):
        self.events.append(("record", source))
        return "recorded-audio"

    def recognize_google(self, audio):
        self.events.append(("recognize", audio))
        return "A deterministic transcript."


class FakeSpeechRecognition:
    def __init__(self):
        self.events = []
        self.source = FakeSource()

    def Recognizer(self):
        return FakeRecognizer(self.events)

    def AudioFile(self, path):
        self.events.append(("open", path))
        return self.source


class TranscriptionTests(unittest.TestCase):
    def test_wav_input_is_opened_and_transcribed_in_order(self):
        speech = FakeSpeechRecognition()

        result = transcribe_audio("audio/saved_audio.wav", speech)

        self.assertEqual(result, "A deterministic transcript.")
        self.assertEqual(
            [event[0] for event in speech.events],
            ["open", "noise", "record", "recognize"],
        )
        self.assertEqual(speech.events[0][1], "audio/saved_audio.wav")
        self.assertEqual(speech.events[1][2], 0.3)
        self.assertEqual(speech.events[3][1], "recorded-audio")

    def test_transcript_is_saved_as_utf8_and_directory_is_created(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = save_transcript(
                "A deterministic transcript.", "saved_text", temporary_directory
            )

            self.assertEqual(
                Path(output).read_text(encoding="utf-8"),
                "A deterministic transcript.",
            )
            self.assertEqual(Path(output).name, "saved_text.txt")

    def test_recognition_error_is_not_silently_swallowed(self):
        class FailingRecognizer(FakeRecognizer):
            def recognize_google(self, audio):
                raise RuntimeError("recognition failed")

        class FailingSpeech(FakeSpeechRecognition):
            def Recognizer(self):
                return FailingRecognizer(self.events)

        with self.assertRaisesRegex(RuntimeError, "recognition failed"):
            transcribe_audio("audio/input.wav", FailingSpeech())


if __name__ == "__main__":
    unittest.main()
