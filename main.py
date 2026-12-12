"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt answering whether AI agents
or humans ship better everyday apps by the end of 2027, and why.

Thesis: agents win, not by being smarter, but by killing bad ideas at
machine speed while a human founder stays loyal to the one bad idea
they fell in love with. Concrete number, a named character, two beats
(overnight cull vs. stubborn defence), one sentence, under 180 chars.
"""

import os

SENTENCE = (
    "By the end of 2027, AI agents ship better everyday apps than humans, "
    "because they murder ten thousand bad ideas overnight while a human "
    "founder defends the one bad idea they love."
)


def main():
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
