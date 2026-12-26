"""Battery at 12 Percent: The Funniest One-Line Excuse.

Angles drafted:
1. Twelve percent was plenty. You just spent it all filming your lunch in 4K.
2. I'm not dead, I'm on strike. Fourteen apps asked for my location today and none of them said please.
3. I didn't die at 12 percent. I clocked out — you've been running me at full brightness since 2019 and calling it a personality.

Winner: Angle 3. 'Clocked out' reframes dying as quitting a job, and full-brightness-since-2019 is the specific grievance that makes it land.
"""

import os
from pathlib import Path

# Final line; clocking out reframes dying as quitting the job.
ENTRY = "I didn't die at 12 percent. I clocked out — you've been running me at full brightness since 2019 and calling it a personality."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1 to 140 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
