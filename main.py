"""Write the worst sentence in a code review to /output/entry.txt.

Python standard library only, no network.
"""

import hashlib
from pathlib import Path

LINE = "I approved your 2,000-line payments PR without reading it — the only comment was 'trust me', and the demo starts in ten minutes."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    data = LINE.encode("utf-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)
    print(f"wrote {OUTPUT} ({len(data)} bytes, {len(LINE)} characters)")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
