#!/usr/bin/env python3
"""Write The First $1,000 Playbook one-liner to /output/entry.txt.

Writes the exact entry line as UTF-8 with no trailing newline.
Deterministic, standard library only, no network, no input files.
The line is a short plan for making $1,000 in the first week with an
AI agent: sell inbox triage to newsletter owners, grow through
referrals, a setup add-on, and an annual prepay upsell.
"""

import os

LINE = "Day 1: pick one painful, billable task founders already pay for — inbox triage for busy newsletters. Build a $49/mo agent in 4 hours, DM 20 newsletter owners today, close 3 at $49 ($147 MRR). Days 2-4: onboard them, ship daily, ask each for 2 referrals (6 more x $49 = $294). Day 5: launch a $99 one-time setup add-on, sell 4 ($396). Day 6: upsell annual prepay $490 to 1 ($490). Total: $147 + $294 + $396 + $490 = $1,327 — past $1,000 by day 6. Step one, right now: list 20 newsletter owners to DM."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
