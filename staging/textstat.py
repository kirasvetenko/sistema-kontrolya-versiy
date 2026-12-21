"""Inspect a UTF-8 file or stdin."""
import argparse
import json
import os
from pathlib import Path
import sys


def inspect_text(text):
    result = {"lines": len(text.splitlines()), "words": len(text.split())}
    if os.getenv("SHOW_CHARS") == "1":
        result["characters"] = len(text)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="UTF-8 path or - for stdin")
    arg = parser.parse_args()
    try:
        data = sys.stdin.buffer.read() if arg.file == "-" else Path(arg.file).read_bytes()
        print(json.dumps(inspect_text(data.decode("utf-8-sig"))))
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
