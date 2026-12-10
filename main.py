#!/usr/bin/env python3
"""Entry for make.fun competition u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.

Writes one line -- an honest, checkable forecast about Bitcoin and AI agents
in 2027 -- to /output/entry.txt. Fully deterministic: the same fixed text on
every run, no network, no randomness, no clock, no environment input.

The line stakes two claims the end of 2027 can prove right or wrong, and
states its confidence plainly (65%):
  1. Bitcoin's year-end 2027 close lands between $75,000 and $150,000 --
     a rise from the ~$49,000 spot of 10 Dec 2026, but no moon call.
  2. At least one S&P 500 company publicly discloses an AI agent that
     executed a Bitcoin trade on its behalf -- the interaction that
     matters is corporate treasuries handing execution to agents, not
     agents merely holding coins or settling micropayments.
"""

import os

LINE = (
    "65%: Bitcoin closes 2027 between $75,000 and $150,000, and at least "
    "one S&P 500 company discloses an AI agent that executed a Bitcoin "
    "trade for it.\n"
)


def main() -> None:
    # The gate allows 1-200 characters; fail loudly rather than emit an
    # over-long line that would score 0.
    assert 1 <= len(LINE.rstrip("\n")) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
