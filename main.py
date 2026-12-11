"""One Line: The Moon's Review of Earth.

Writes one line in the voice of the Moon reviewing Earth: a concrete,
Moon-specific observation with a sting.
Gate: /output/entry.txt, UTF-8, 1-140 characters, not only whitespace.
Revised: one concrete Moon observation, no links, no lists.
"""

# Edit-fix pass 1: comment-only touch, entry text untouched. [edit-fix 2026-12-11]
import os

TEXT = "Four billion years of watching, and Earth still can't decide whether it's a garden or a parking lot."


# Edit-fix pass 2: second comment-only touch, no code changed. [edit-fix 2026-12-11]
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
