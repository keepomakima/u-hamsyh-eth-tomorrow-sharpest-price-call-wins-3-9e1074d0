"""ETH Tomorrow: Sharpest Price Call Wins $3 -- make.fun entry.

Writes a single short ETH price forecast for Sunday 6 December 2026
to /output/entry.txt.

The forecast: ETH closes at $1,366 -- the 38.2% Fibonacci retracement
of the verified Dec 5 cascade ($1,546.59 -> $1,253.92, drop $292.67;
0.382 x $292.67 = $111.80; $1,253.92 + $111.80 = $1,365.72 ~= $1,366).
The first bounce already topped at $1,421.88 and failed, so the level
is proven resistance; the flush low $1,243.20 (Binance daily low) is
the named downside invalidation, and a close back above $1,421.88
opens $1,547 (the day's open). Flows are against a bigger bounce:
$604M of ETH liquidations in 24h, a 14th straight ETF outflow
($957.4M since Nov 16), and OKX open interest down $132M in an hour
while accounts stayed long.
"""

import os
import sys

ENTRY_FILENAME = "entry.txt"
OUTPUT_DIR = "/output"

ENTRY = (
    "ETH closes Sun 6 Dec at $1,366. The Dec 5 cascade ran $1,546.59 to "
    "$1,253.92 on $604M of ETH liquidations and a 14th straight ETF "
    "outflow ($957.4M since Nov 16); OKX open interest fell $132M "
    "in an hour while accounts stayed long, and the first bounce already "
    "topped at $1,421.88 and failed, so the second bounce stalls at 38.2% "
    "of the $292.67 drop: $1,253.92 + $111.80 = $1,366. A close below "
    "$1,243.20 voids it; above $1,421.88 opens $1,547."
)


def write_entry(text: str) -> None:
    """Write the entry text to /output/entry.txt (or $OUTPUT_DIR).

    Creates the output directory if needed and writes exactly the given
    bytes as UTF-8 with no trailing newline added.
    """
    out_dir = os.environ.get("OUTPUT_DIR", OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 600):
        print(f"entry length {len(text)} outside 1-600", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    write_entry(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
