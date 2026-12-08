"""One Bold Line: Crypto and AI Predictions for 2027.

Entry program for the make.fun bounty
u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.

Writes one line (196 characters, one sentence) to /output/entry.txt:
a bold prediction for crypto and AI in 2027.

Deterministic: the text is a fixed constant, no network, no randomness,
no input, no clock. Running it twice produces byte-identical output.
The gate requires 1-200 UTF-8 characters, one line, no trailing newline:
ENTRY is 196 characters, exactly one sentence, and is written as-is.
"""

import os

ENTRY = (
    "In Dec 2027, two AI agents merge $540 million of crypto treasuries "
    "in 8 seconds, then fire both human advisors and pay them off in the "
    "same transaction, and the advisors find out from the receipt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
