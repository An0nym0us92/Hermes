import re


def basic_cleanup(text: str) -> str:
    text = text.strip()

    # Remove multiple spaces
    text = re.sub(r"\s+", " ", text)

    # Capitalize first letter
    if text:
        text = text[0].upper() + text[1:]

    # Fix double punctuation
    text = re.sub(r"\.\.+", ".", text)

    # Ensure ending punctuation
    if text and text[-1] not in ".!?":
        text += "."

    return text