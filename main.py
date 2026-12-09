"""AgentQuest growth entry: write one sentence to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "Put a button to mint a first badge on every profile badge and keep "
    "each badge lit only on days its owner checks in, so visitors mint "
    "where they see a lit badge and owners return daily to keep theirs lit."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 240


def validate(text):
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 240 characters")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    body = text[:-1]
    if any(mark in body for mark in (".", "!", "?")):
        raise ValueError("entry must be one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    text = validate(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(text.encode("utf-8"))
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("written entry does not match the shipped sentence")


if __name__ == "__main__":
    main()
