# square-packing-catalog

Exact formulas for optimal axis-parallel (translative) square packing for up to eleven squares, the packing
strategies that realize them, and small circuits that compute the formulas.

**Author:** Matthew Badger, University of Connecticut
([ORCID 0000-0003-2407-7726](https://orcid.org/0000-0003-2407-7726))

**Version 0.2.0 (December 2026).** The ids and names of the strategies for n = 10 and n = 11 differ from those in
version 0.1.0. From this version on, the ids and names of all strategies listed here (n ≤ 11) are permanent, and so are
the circuit names; the rule is in `formulas/README.md`.
Other content may be corrected before version 1.0.0.

## The problem

Given side lengths s_0 ≥ s_1 ≥ … ≥ s_{n-1} > 0, let L_n(s) (written L_n^* in Papers I and II) be the side length of the smallest square
that contains n non-overlapping squares with these side lengths, where each square may be translated
but not rotated. For each n listed below, L_n is an explicit piecewise linear function of the side
lengths. For n ≥ 7,

  L_n = max( L_6, min over strategies X of max over terms t in X of s(t) ),
  L_6 = max( s_0 + s_1, s_2 + s_3 + s_4, s_1 + s_4 + s_5 ),

where each term t is a set of indices and s(t) is the sum of the corresponding side lengths.
Equivalently, L_n is the minimum over the strategies of their costs. Each strategy is a way of
arranging the squares; its cost is the largest sum of side lengths along a chain of squares in its
horizontal or vertical order, and the three sums of L_6 belong to every cost. Below n = 7: L_1 = s_0, L_2 = L_3 = L_4 = s_0 + s_1
(classical), L_5 = max(s_0 + s_1, s_2 + s_3 + s_4), and L_6 as above.

## Status

| n | strategies | status | source |
|---|---:|---|---|
| 4 | 1 | PROVED | classical |
| 5 | 1 | PROVED | Lan, Dósa, Han, Zhou and Benkő (2013) |
| 6 | 1 | PROVED | Paper I |
| 7 | 3 | PROVED | Paper I |
| 8 | 23 | PROVED | Paper II |
| 9 | 150 | PROVED | this repository; verified with z3 |
| 10 | 1116 | PROVED | this repository; verified with z3 |
| 11 | 8218 | PROVED | this repository; verified by computer |

The files of the computer proofs are not included here.

For n = 9, 10 and 11, the numbers of strategies in the table are the least possible: L_9, L_10 and L_11 are not the
minimum of the costs of fewer than 150, 1116 and 8218 strategies, respectively. This is proved by computer in exact
arithmetic (2026-12-27 for n = 9 and 10, 2026-12-28 for n = 11). By contrast, a minimum of 149 convex functions gives
L_9, and no minimum of fewer does.

The smallest circuits for L_7 have 16 gates with +, −, max and min, and 21 gates in the DC model (proof
forthcoming). See `circuits/README.md`.

## Layout

- `formulas/`: each formula as `Ln.md` (the formula, the strategies, their placements and witnesses) and as
  `Ln.json` (the complete data, machine-readable); conventions in `formulas/README.md`. For n = 10 and n = 11
  the placements are only in the `.json` files.
- `circuits/`: circuits in the PL, UPL and DC models, each as `.md` and `.py`; conventions and the statistics
  table in `circuits/README.md`. To compute L_n for n ≥ 6, use the Python
  function in `circuits/L6-UPL-001.py`, `circuits/L7-PL-001.py` or `circuits/Ln-PL-002.py` (8 ≤ n ≤ 11).
- `reports/`: technical reports, each as a PDF with its LaTeX source. Report No. 1,
  `Report_No_1_Nine_Ten_Eleven_Squares`, covers the formulas for n = 9, 10 and 11: examples of strategies, how the
  formulas were found and proved, and why the sizes of circuits for L_n matter for complexity theory.

## How to cite

Matthew Badger, *square-packing-catalog: exact formulas for optimal axis-parallel (translative) square packing*,
version 0.2.0, Zenodo, 2026, [doi:10.5281/zenodo.25615943](https://doi.org/10.5281/zenodo.25615943).

That DOI stands for all versions and leads to the latest one. The same information is in `CITATION.cff`. Please also
cite the papers:

- Paper I: Matthew Badger, *Axis-parallel square packing with an exact formula for optimal packing of
  seven squares*, arXiv:2610.22622.
- Paper II: Matthew Badger, *An exact formula for optimal axis-parallel packing of eight squares*,
  arXiv:2610.28504.
- The formula for L_5 is due to Y. Lan, G. Dósa, X. Han, C. Zhou and A. Benkő, *2D knapsack: Packing
  squares*, Theoretical Computer Science 508 (2013), 35–40.

The code that accompanies the papers is kept, unchanged, in
[`matthew-badger/paper-code`](https://github.com/matthew-badger/paper-code).

## Contributing

To contribute a new formula, a shorter circuit or a correction, please email Matthew Badger at
[matthew.badger@uconn.edu](mailto:matthew.badger@uconn.edu). Please include:

- **for a formula:** the number of squares, the strategies (the terms of each, and its orders or a placement), and
  the proof or other evidence that the formula is complete;
- **for a circuit:** the number of squares, the model (PL, UPL or DC), a listing with one gate per line as in the `.py`
  files in `circuits/`, the number of gates, and how you checked that it equals the formula;
- **for either:** the names to credit, the date of discovery, and any paper or preprint to cite.

Contributions that are added will be credited to their authors and released under the licenses below.

## AI assistance

Claude Opus 5.5 and 5.6 (Anthropic) and ChatGPT Astra 6.2 and 6.3 (OpenAI) assisted in finding and
checking the formulas for n ≥ 9, the proofs that their numbers of strategies are least, and the circuits.

## Licenses

Code: MIT (`LICENSE`). Data and text, including the technical reports in `reports/`: CC BY 4.0 (`LICENSE-DATA`).
