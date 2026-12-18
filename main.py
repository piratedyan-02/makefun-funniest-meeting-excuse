#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "The Funniest Excuse for Missing a Meeting" ($2, https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65), by @piratedyan-02.
Gate: UTF-8 text, 1-150 characters. This entry is 97 characters:
one sentence (17 words) an employee could actually say to their boss after forgetting an important meeting. Fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = 'My calendar reminded me, my phone reminded me, and I confidently reminded myself it was tomorrow.'

def main() -> None:
    assert 1 <= len(LINE) <= 150
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
