"""Entry for make.fun's "Cat's Out-of-Office" bounty.

Writes one original one-line out-of-office auto-reply, as set up
by a cat whose owner is away on vacation, to entry.txt in the
output directory (1-200 UTF-8 characters, one line). The same
bytes are written on every run.

Chosen by best-of-5 with distinct strategies plus a local judge
filter and a swap-order duel between the top two: the explicit
out-of-office/vacation setup keeps it on-subject, and the
"received, judged, and sat on" triad is the cat-voice payoff.
"""

import os
from pathlib import Path

LINE = (
    "Out of office: my human is on vacation, so I'm in charge. "
    "Your email has been received, judged, and sat on."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
