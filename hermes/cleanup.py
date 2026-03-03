def basic_cleanup(text: str) -> str:
    text = text.strip()

    if not text:
        return ""

    # Capitalize first letter
    text = text[0].upper() + text[1:]

    # Ensure ending punctuation
    if text[-1] not in ".!?":
        text += "."

    return text