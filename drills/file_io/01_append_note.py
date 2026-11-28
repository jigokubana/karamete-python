"""Drill 01: append notes to a text file with auto-created directory."""

import os
import sys


def append_note(filepath: str, text: str) -> None:
    folder = os.path.dirname(filepath)
    if folder:
        os.makedirs(folder, exist_ok=True)
    is_new = not os.path.exists(filepath)
    with open(filepath, "a", encoding="utf-8") as f:
        if is_new:
            f.write("=== NOTES ===\n")
        f.write(text + "\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python 01_append_note.py <текст заметки>')
        sys.exit(1)

    text = " ".join(sys.argv[1:])
    append_note("tmp_logs/notes.txt", text)
    print('Сохранено.')
