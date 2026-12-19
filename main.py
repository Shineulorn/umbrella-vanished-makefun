"""Umbrella excuse entry for make.fun."""
import os

# One line, first person as the umbrella.
ENTRY = "The wind offered me a better owner, and frankly, he holds on tighter."
MAX_CHARS = 200


def main():
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
