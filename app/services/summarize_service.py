import re


class SummarizeService:
    @staticmethod
    def summarize(text: str) -> str:
        """
        Simple extractive summarizer.
        Returns the first 2-3 sentences.
        """

        sentences = re.split(r'(?<=[.!?])\s+', text.strip())

        if len(sentences) <= 2:
            return text.strip()

        return " ".join(sentences[:2]).strip()