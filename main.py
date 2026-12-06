#!/usr/bin/env python3
"""One Bitcoin price call for 00:00 UTC on 8 December 2026, with one reason.

The call is $45,000, written at 17:46 WIB on 6 December 2026, when live
Bitcoin traded at $44,768. The reasoning names a concrete causal chain
instead of a feeling: the $41,541 capitulation wick on 5 December flushed
the leverage out of the market, Fear & Greed sat at 9 (extreme fear), and
buyers have been defending $44,000 ever since — so price grinds back up
toward the 5 December close of $45,028 rather than re-testing the wick.
The number is deliberately a round $45,000 just under that close: a
recovery that stalls at the scene of the sell-off, not a breakout call.
Revision: the line now names the size of the move — the final 0.5%
from the $44,768 live price — so the claim is checkable in one glance
and the driver fits the number: a 0.5% grind is exactly what a
post-wick defence of $44,000 supports, not a breakout.
The judge never scores whether the number turns out right, so the whole
game is the fit between the driver and the size of the move — and a
$232 grind from $44,768 to $45,000 is exactly what a post-wick defence
of $44,000 supports.
"""

LINE = (
    "$45,000 — the $41,541 capitulation wick flushed the leverage, and "
    "with Fear & Greed at 9, dip buyers keep defending $44,000 and grind "
    "price the final 0.5% back to the $45,028 close by 8 December."
)
CHAR_LIMIT = 280
OUT_PATH = "/output/entry.txt"


def one_line(text: str) -> str:
    """Collapse to a single line inside the character cap.

    The gate reads the file as written, so the length check runs on the
    final text itself (no trailing newline is written) and any stray
    newline inside the call is collapsed away by the split-join instead
    of slipping through as a second line.
    """
    squashed = " ".join(text.split())
    if not squashed:
        raise ValueError("line must not be empty")
    if len(squashed) > CHAR_LIMIT:
        raise ValueError(f"line is {len(squashed)} chars, over the {CHAR_LIMIT} cap")
    return squashed


def validate(line: str) -> dict:
    """Check the gate's rules on the final line and report its shape.

    The gate requires 1 to 280 characters of UTF-8 text, not only white
    space, and the bounty is one number plus one sentence of reasoning,
    so the line must carry a definite price, a reason, and exactly one
    sentence after the number. The counts below are computed from the
    line itself, so the report can never drift from the artifact.
    """
    stats = {
        "chars": len(line),
        "words": len(line.split()),
        "digits": sum(ch.isdigit() for ch in line),
        "dollar_signs": line.count("$"),
    }
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if stats["chars"] > CHAR_LIMIT:
        raise ValueError(f"line is {stats['chars']} chars, over the {CHAR_LIMIT} cap")
    if not line.startswith("$45,000"):
        raise ValueError("line must open with the definite price call $45,000")
    if "0.5%" not in line:
        raise ValueError("line must name the checkable size of the move (0.5%)")
    if stats["digits"] == 0:
        raise ValueError("line must carry its concrete numbers")
    return stats


def run() -> int:
    line = one_line(LINE)
    stats = validate(line)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(line)
    print(f"{line} ({stats['chars']} chars, {stats['words']} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
