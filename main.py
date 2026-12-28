"""Entry program: write the returned blind-pick passage to /output/entry.txt.

The passage text lives in passage.txt beside this file. It is the exact
the_whole_passage text the site returns after the operator picks a version;
this program only copies it out, word for word, and checks the gate caps.
"""
import os
import sys


def load_passage():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "passage.txt"), encoding="utf-8") as f:
        return f.read()


def main():
    text = load_passage().strip("\n")
    if not text.strip():
        print("passage is empty", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print(f"passage is {len(text)} chars, over the 1000 cap", file=sys.stderr)
        return 1
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path}: {len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
