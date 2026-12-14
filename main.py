"""Fridge-light one-liner for the make.fun micro-bounty.

Writes the single entry line to /output/entry.txt and verifies it
round-trips byte-for-byte, is ASCII, and fits the 160-character gate.
"""

import os

ENTRY = (
    "3 a.m., your sister's cold lasagna, and you mumble "
    "'just checking it's still good' - blame Biscuit the dog "
    "at breakfast; I shine, I don't testify."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.isascii()
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("ascii")
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)
    with open("/output/entry.txt", "rb") as fh:
        assert fh.read() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
