"""One sentence: the lie you tell yourself every morning.

Writes one sentence, at most 240 characters, to
/output/entry.txt: three small promises negotiated down
before feet touch the floor.
"""
import os

ENTRY = (
    "I tell myself today I will answer that one message, "
    "drink water before coffee, and be in bed by eleven, "
    "then negotiate all three down before my feet land."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
