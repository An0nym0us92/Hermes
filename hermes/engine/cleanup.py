"""
cleanup.py

Post-processing utilities for Hermes transcriptions.

Speech-to-text systems often produce raw text that lacks
basic formatting such as capitalization or punctuation.

This module performs lightweight cleanup so the pasted
transcription feels natural in normal writing contexts.

The goal is intentionally minimal processing — we do NOT
attempt grammar correction or heavy NLP rewriting.
"""


def basic_cleanup(text: str) -> str:
    """
    Perform minimal formatting on transcribed text.

    Operations performed:

    1. Remove leading/trailing whitespace
    2. Capitalize the first character
    3. Ensure the sentence ends with punctuation

    Parameters
    ----------
    text : str
        Raw transcription from Whisper.

    Returns
    -------
    str
        Cleaned transcription ready for clipboard paste.
    """

    # Remove surrounding whitespace
    text = text.strip()

    # If the transcription is empty after trimming,
    # return immediately.
    if not text:
        return ""

    # Capitalize the first letter of the sentence.
    text = text[0].upper() + text[1:]

    # Add punctuation if missing.
    if text[-1] not in ".!?":
        text += "."

    return text