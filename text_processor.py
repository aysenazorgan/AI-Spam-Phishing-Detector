import re


def clean_text(text):
    """Normalize text for machine learning analysis."""

    text = text.lower()

    # Replace URLs with a common token
    text = re.sub(r"https?://\S+|www\.\S+", " urltoken ", text)

    # Replace email addresses
    text = re.sub(r"\S+@\S+\.\S+", " emailtoken ", text)

    # Replace numbers
    text = re.sub(r"\d+", " numbertoken ", text)

    # Remove special characters
    text = re.sub(r"[^a-z\s]", " ", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text


def preprocess_messages(messages):
    """Preprocess a collection of messages."""
    return [clean_text(message) for message in messages]
