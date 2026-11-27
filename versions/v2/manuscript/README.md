# McCormack and Zelinsky’s Question 38 and a carry graph for strongly pseudoperfect families

Compile `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`), or run `pdflatex note.tex` twice. The bibliography is inline. The source uses Latin Modern, AMS math, geometry, booktabs, hyperref, and xurl.

The pinned Lean declaration linked in the note proves strong pseudoperfection of `60 * 2^j` for every natural `j`. The written proofs establish endpoint membership, the least exponent for odd part 15, and effective ultimate periodicity for every fixed positive odd part. The classification for odd part 9 applies the general theorem to an exact finite graph calculation.

Run `python3 verify.py` to check the displayed witnesses at `2 <= a <= 199` for odd part 15 and reproduce the odd-part-9 graph calculation through depth 14. The program independently compares the odd-part-9 tests against orbit subset sums at `0 <= a <= 12` and checks the two excluded exponents for odd part 15. Expected output is in `verification.txt`.

The note is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).
