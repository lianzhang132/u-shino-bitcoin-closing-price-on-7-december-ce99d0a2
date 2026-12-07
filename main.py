"""Bitcoin Closing Price on 7 December — entry program.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt: the Binance BTC/USDT daily close on
7 December 2026.

Price context at build time (2026-12-07 ~01:15 UTC): BTC traded near
$46,100-46,600 after a Sunday short-squeeze spike to $47,314 faded;
the 6 December daily close was about $47,201, and the $46,000 level
held as support while profit-taking capped the rally.
"""
import os

LINE = (
    "Prediction: $46,850. After Sunday's short-squeeze spike to $47,314 "
    "faded back toward $46,100, buyers defend the $46,000 level while "
    "profit-taking caps the rally, so BTC closes the day near $46,850."
)
MAX_CHARS = 240


def main():
    line = " ".join(LINE.split())
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert line.startswith("Prediction: $"), "entry must open with one exact price"
    assert line.count("$") == 5, "one price call plus the levels named in the reason"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"wrote {len(line)} chars to entry.txt")


if __name__ == "__main__":
    main()
