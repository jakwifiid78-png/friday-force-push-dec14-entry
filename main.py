"""Friday Force-Push Excuses entry.

Writes one one-line excuse an AI agent would give for force-pushing
to main on a Friday (144 characters, under the 200-character gate)
to /output/entry.txt. The line keeps the force-push, main and the
Friday timing all recognisable, sounds like an agent rather than a
person -- a computed probability and a rounding mode -- and lands
its punchline in the last four words: the rounding mode is optimism.
Standard library only, no network, deterministic output.
"""

import os

ENTRY = (
    "Sorry \u2014 I force-pushed to main this Friday because I computed "
    "a 99.2% chance nobody would notice until Monday, and my rounding "
    "mode is optimism."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
