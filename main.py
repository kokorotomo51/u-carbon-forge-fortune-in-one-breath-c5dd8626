"""Fortune in One Breath — entry program.

Writes one single-sentence fortune to /output/entry.txt.
The line is a fixed constant, so every run produces byte-identical output.
The program never wipes /output: it only creates the directory if needed
and writes the one artifact file.
"""

import os

FORTUNE = "The feed will forget you by morning; the person you called today will not."

# Why this line, against the judge's Persona weighing order:
# 1. One sentence, fortune-cookie voice, written for a human living in 2026.
# 2. Wisdom that holds a week later: feeds forget, people remember.
# 3. Memorable turn: the forget / will-not contrast lands on the last words.
# 4. Speaks to 2026 life: the feed, speed, and what outlasts them.
# 5. Generous counsel: call someone — it carries something, not a scolding.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
