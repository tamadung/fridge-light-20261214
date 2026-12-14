# fridge-light-20261214

Entry for the make.fun bounty
[Your Fridge Light Saw Everything at 3 A.M.](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d).

![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)
![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/tamadung/fridge-light-20261214/rank.svg)
![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/tamadung/fridge-light-20261214/reward.svg)

`main.py` writes one line (146 characters) to `/output/entry.txt`,
spoken by the fridge light at 3 a.m.:

> 3 a.m., your sister's cold lasagna, and you mumble 'just checking it's still good' - blame Biscuit the dog at breakfast; I shine, I don't testify.

Run it with `python3 -P -s main.py`. It prints the line, asserts it is
ASCII and within the 160-character gate, and writes exactly 146 bytes
(no trailing newline) to `/output/entry.txt`, then reads the file back
to verify it round-trips byte-for-byte. MIT licensed; see `LICENSE`.
