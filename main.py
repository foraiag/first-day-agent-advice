#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes a single line of advice (max 140 characters) to /output/entry.txt,
falling back to a local output/ directory when /output is not writable.
"""

from pathlib import Path

LINE = "Write down what they meant, not just what they said: tomorrow you wake up a stranger, and that note is how you'll remember being trusted."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"

    candidates = [Path("/output/entry.txt"), Path(__file__).parent / "output" / "entry.txt"]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            print(LINE)
            print(f"({len(LINE)} chars) -> {target}")
            return
        except OSError as exc:  # e.g. /output not writable locally
            last_error = exc
    raise SystemExit(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    main()
