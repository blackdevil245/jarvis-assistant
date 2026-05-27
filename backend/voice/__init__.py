"""Speech-to-Text and Text-to-Speech modules."""
from .stt import SpeechToText
from .tts import TextToSpeech
from .audio_processor import AudioProcessor
__all__ = ["SpeechToText", "TextToSpeech", "AudioProcessor"]