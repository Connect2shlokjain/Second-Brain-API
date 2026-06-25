from deep_translator import GoogleTranslator


class TranslateService:
    @staticmethod
    def translate(text: str, target_language: str) -> str:
        """
        Translate text using GoogleTranslator.
        """

        language_map = {
            "English": "en",
            "Hindi": "hi",
            "French": "fr",
            "German": "de",
            "Spanish": "es",
        }

        translated_text = GoogleTranslator(
            source="auto",
            target=language_map[target_language]
        ).translate(text)

        return translated_text