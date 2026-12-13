#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

The call, made Sunday 13 Dec 2026 with BTC near $47,600 after the Fed's
9 Dec hike to 4.00-4.25% and a washout low of $45,624 on 10 Dec:
next Friday (18 Dec) is the morning the Bank of Japan is expected to
raise its policy rate to 1.50%, its highest since 1995. The hike itself
is priced in (roughly 91-93% in swaps, all 70 economists in Reuters'
1-9 Dec poll), so the market-moving part is the guidance: Nikkei and
Kyodo report the BoJ plans to keep hiking through 2027, which is what
unwinds yen-funded long positions. One dated catalyst, one number
slightly below spot: $46,850.
"""

import os

LINE = (
    "Bitcoin $46,850 on Friday 18 Dec: the BoJ's priced-in hike to 1.50% "
    "lands that morning, and hawkish 2027 guidance unwinds yen-funded longs."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert LINE.strip() and 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write bytes explicitly so no newline translation can alter the line.
    with open(path, "wb") as fh:
        fh.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
