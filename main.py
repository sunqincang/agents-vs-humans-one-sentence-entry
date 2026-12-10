"""One-sentence entry: Agents vs Humans — who ships better everyday apps.

Writes a single sentence to /output/entry.txt.
"""

import os

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than humans, "
    "because they can test a thousand interface variants overnight while a human "
    "team debates the first."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, "sentence must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
