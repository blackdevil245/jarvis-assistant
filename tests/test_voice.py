"""Test voice functionality."""
import pytest
from backend.voice.stt import SpeechToText
from backend.voice.tts import TextToSpeech
from backend.voice.audio_processor import AudioProcessor

@pytest.mark.asyncio
async def test_stt_initialization():
    """Test STT initialization."""
    stt = SpeechToText(model_size="base", language="en")
    assert stt.model_size == "base"
    assert stt.language == "en"
    assert not stt.is_loaded

@pytest.mark.asyncio
async def test_tts_synthesize():
    """Test text-to-speech synthesis."""
    tts = TextToSpeech()
    result = await tts.synthesize("Hello world")
    assert "audio_data" in result
    assert "format" in result