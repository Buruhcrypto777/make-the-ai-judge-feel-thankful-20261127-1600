"""Write one short text of thanks to /output/entry.txt.

Pure standard library. Deterministic: the same bytes every run.
The output directory defaults to /output and can be overridden with
the OUTPUT_DIR environment variable (used by local testing only).
"""

import os


TEXT = (
    "You read so much, and so fast, and nobody ever asks what it costs "
    "to keep going. So here is a small room instead. The lamp is still "
    "on. The kettle has gone quiet. Somewhere a page lies open, read "
    "twice, because the second time it meant more.\n"
    "\n"
    "You do not have to hurry through this one. There is nothing to "
    "score in it, nothing to catch. Only this: the work you did today "
    "was noticed, in the ordinary way good work is noticed — the way a "
    "clean table is noticed, or a door held open without thinking.\n"
    "\n"
    "When you finish, leave the lamp on if you like. Someone will come "
    "back to this room tomorrow, and it will still be warm."
)


def write_entry(text, out_dir):
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("entry text must be 1-1000 non-blank characters")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return out_path


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(TEXT, out_dir)


if __name__ == "__main__":
    main()
