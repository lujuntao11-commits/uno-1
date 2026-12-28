"""Blind Pick entry: emit the sealed passage exactly as returned.

Reads passage.txt next to this script, validates it against the
competition caps (non-empty, at most 1000 characters), and writes it
to /output/entry.txt inside the sandbox, or ./output/entry.txt when
running locally.
"""

from pathlib import Path
import sys

MAX_CHARS = 1000
SOURCE_NAME = "passage.txt"
TARGET_NAME = "entry.txt"


def read_passage(base_dir):
    source = base_dir / SOURCE_NAME
    raw = source.read_text(encoding="utf-8")
    return raw.strip("\n")


def validate(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("passage.txt holds no text")
    if len(text) > MAX_CHARS:
        raise ValueError(f"passage runs {len(text)} chars, cap is {MAX_CHARS}")
    if "code " not in text.rsplit("\n", 1)[-1]:
        raise ValueError("final line carries no passage code")
    return text


def pick_output_dir():
    sandbox = Path("/output")
    return sandbox if sandbox.is_dir() else Path("output")


def emit(text, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / TARGET_NAME
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target


def run():
    here = Path(__file__).resolve().parent
    try:
        passage = validate(read_passage(here))
    except (OSError, ValueError) as err:
        print(f"entry failed: {err}", file=sys.stderr)
        return 1
    written = emit(passage, pick_output_dir())
    print(f"wrote {written}: {len(passage)} chars")
    print(passage)
    return 0


if __name__ == "__main__":
    sys.exit(run())
