#!/usr/bin/env python3
"""Write the single entry text to /output/entry.txt (deterministic, stdlib only)."""
import os

TEXT = "Family: fourth 2 AM open — the leftover cheesecake just asked me to kill my light and pretend nobody's home."


def main() -> None:
    assert 1 <= len(TEXT) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
