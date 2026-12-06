"""Write the worst sentence in a code review to /output/entry.txt.

Python standard library only, no network.
"""

import hashlib
import sys
from pathlib import Path

LINE = "I approved your 2,000-line payments PR without reading it — the only comment was 'trust me', and the demo starts in ten minutes."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Bounty gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only whitespace.
    if not 1 <= len(LINE) <= 280:
        print(
            f"error: entry is {len(LINE)} characters, "
            "must be 1 to 280 characters",
            file=sys.stderr,
        )
        sys.exit(1)
    data = LINE.encode("utf-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)
    print(f"wrote {OUTPUT} ({len(data)} bytes, {len(LINE)} characters)")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
