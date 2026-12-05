"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes a one-or-two-sentence Solana price call for tomorrow to
/output/entry.txt (the program/v1 harness contract).

The call below is anchored to live market data researched on
2026-12-05 ~07:20 WIB (00:20 UTC): SOL had just flushed -17% in 24h
to about $57 (24h range $52-$70, Dec 4 close $66.72), its sharpest
one-day drop of the year, with the $52 low marking the capitulation
print. A call for tomorrow (Dec 6) must respect that tape: a modest
oversold bounce is the base case, not a V-shaped recovery, and the
$52 low is the natural invalidation level.
"""

import os

# --- The call -----------------------------------------------------------
# Tomorrow's SOL close, the thesis, and the invalidation level.
CALL = (
    "SOL closes tomorrow at $60: today's -17% flush to $52 liquidated "
    "late longs and trapped shorts, so an oversold bounce to the $60-$62 "
    "shelf is the path of least resistance - still below the $66.72 "
    "close, so a relief bounce, not a reversal. "
    "Wrong if SOL loses $52: that opens $45 and kills the bounce."
)

MAX_CHARS = 300


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    assert text.count(".") >= 1, "entry must be at least one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"[{len(text)} chars -> /output/entry.txt]")


if __name__ == "__main__":
    main()
