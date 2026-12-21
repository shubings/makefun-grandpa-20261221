"""Grandpa's funniest one-liner, as a text he would really send.

Joke construction: the message performs every grandpa-text ritual —
announcing who he is, reporting the phone's unread count as news, and
signing off formally inside a text. The twist is Grandma's audit:
of 47 unread messages, 46 are from Grandpa himself, which quietly
reveals he has been texting into the void and counting his own
messages as incoming mail. The "(sent from my iPhone)" coda seals
the authenticity, as if the phone insisted on taking credit.
"""

import os

LIMIT = 200

ENTRY = (
    "Happy birthday. This is Grandpa. The phone says I have 47 unread "
    "messages but your grandmother says 46 are from me. Call when you can. "
    "Love, Grandpa (sent from my iPhone)"
)


def destination_path():
    """Pick $MAKEFUN_OUTPUT_DIR, else /output, else the current folder."""
    from_environment = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_environment:
        return os.path.join(from_environment, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(".", "entry.txt")


def validate_entry(text):
    """Revision pass: reject blank or padded text before writing."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no padding")
    if len(text.split()) < 3:
        raise ValueError("entry is too short to land as a joke")
    return text


def main():
    validate_entry(ENTRY)
    assert 1 <= len(ENTRY) <= LIMIT, f"length {len(ENTRY)}, limit {LIMIT}"
    assert "\n" not in ENTRY, "must stay on one line"
    path = destination_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as writer:
        writer.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
