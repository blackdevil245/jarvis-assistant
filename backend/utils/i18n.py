"""Internationalization (i18n) manager."""
from typing import Dict, Optional
import os
import json

class I18nManager:
    """Manages internationalization and localization."""
    def __init__(self, default_language: str = "en") -> None:
        self.default_language = default_language
        self.current_language = default_language
        self.translations: Dict[str, Dict[str, str]] = {}
        self.supported_languages = ["en", "es", "fr", "de", "ja", "zh"]
    
    def set_language(self, language: str) -> bool:
        if language in self.supported_languages:
            self.current_language = language
            return True
        return False
    
    def translate(self, key: str, language: Optional[str] = None) -> str:
        lang = language or self.current_language
        if lang in self.translations:
            return self.translations[lang].get(key, key)
        return key