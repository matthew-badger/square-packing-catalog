# Circuits

Small circuits that compute the formulas L_n exactly.

## Models

All circuits are homogeneous: the inputs are the side lengths s0, s1, … only, and no constants occur.
Every gate is binary and costs one.

- **PL**: gates +, −, max, min.
- **UPL**: gates +, max, min (no subtraction). Every UPL circuit is also a PL circuit. A circuit without
  subtraction is named UPL.
- **DC**: the output is L = A − B, where A and B are built from + and max only. The final subtraction is the
  only − gate, and no min occurs. Registers may be shared between A and B; every + and max gate is counted
  once, and the final subtraction counts as one gate. A is called the numerator and B the denominator.

A circuit equals L_n on the closed cone s0 ≥ s1 ≥ … ≥ s(n−1) ≥ 0, so it applies to inputs of any size.
The inputs must be sorted in this order. The arithmetic is exact on integers and on `fractions.Fraction`.

## Files and conventions

- `Ln-MODEL-NNN.md` and `Ln-MODEL-NNN.py`: one circuit; NNN is a three-digit circuit number. A posted numbered
  circuit is never changed, although its description may be corrected; a new circuit gets the next number.
- For each n and model, the circuit with the highest number is the shortest known.
- Registers: inputs `s0, s1, …`; output `L`; intermediate registers in letter-prefixed blocks `a0, a1, …`,
  `b0, …`, skipping `s` (`r9` is followed by `t0`), then `aa0, …`. A blank line separates blocks, and a comment
  says what each block computes. Every line is valid Python, and each line is one gate.
- In descriptions and comments, a string of digits denotes a sum of side lengths: 234 means s2 + s3 + s4.
- Depth is the largest number of gates on a path from an input to the output.
- Verified: **z3** means that the circuit was proved equal to the formula in `../formulas/` for every sorted input,
  using z3.

## Minimum sizes

| n | model | gates | minimum? |
|---|---|---:|---|
| 6 | PL and UPL | 6 | yes; no circuit with five gates computes L_6 (exhaustive check) |
| 7 | PL | 16 | yes (2026-12-20; proof forthcoming) |
| 7 | UPL | 16 | yes; every UPL circuit is a PL circuit |
| 7 | DC | 21 | yes (2026-12-20; proof forthcoming) |

For n ≥ 8 the minimum sizes are open.

## Statistics

All circuits and minimum sizes are due to Matthew Badger.

| circuit | model | total | + | − | max | min | depth | verified | date |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| L6-UPL-001 | UPL | 6 | 4 | 0 | 2 | 0 | 4 | z3 | 2026-12-13 |
| L7-DC-001 | DC | 21 | 13 | 1 | 7 | 0 | 8 | z3 | 2026-12-20 to 2026-12-21 |
| L7-PL-001 | PL | 16 | 7 | 2 | 5 | 2 | 9 | z3 | 2026-11-29 to 2026-11-30 |
| L7-UPL-001 | UPL | 16 | 9 | 0 | 5 | 2 | 7 | z3 | 2026-11-29 to 2026-11-30 |
| L8-DC-001 | DC | 106 | 70 | 1 | 35 | 0 | 18 | z3 | 2026-12-24 |
| L8-PL-001 | PL | 63 | 10 | 21 | 15 | 17 | 19 | z3 | 2026-12-24 |
| L8-PL-002 | PL | 61 | 17 | 11 | 15 | 18 | 17 | z3 | 2026-12-29 |
| L9-DC-001 | DC | 675 | 444 | 1 | 230 | 0 | 42 | z3 | 2026-12-24 |
| L9-PL-001 | PL | 267 | 34 | 44 | 92 | 97 | 61 | z3 | 2026-12-24 |
| L9-PL-002 | PL | 258 | 39 | 38 | 87 | 94 | 50 | z3 | 2026-12-29 |
| L10-DC-001 | DC | 4149 | 2497 | 1 | 1651 | 0 | 72 | z3 | 2026-12-24 |
| L10-PL-001 | PL | 1779 | 107 | 139 | 710 | 823 | 127 | z3 | 2026-12-24 |
| L10-PL-002 | PL | 1596 | 106 | 139 | 615 | 736 | 62 | z3 | 2026-12-29 |
| L11-DC-001 | DC | 26691 | 15599 | 1 | 11091 | 0 | 81 | z3 | 2026-12-24 |
| L11-PL-001 | PL | 10848 | 358 | 236 | 4661 | 5593 | 100 | z3 | 2026-12-24 |
| L11-PL-002 | PL | 9259 | 352 | 242 | 3935 | 4730 | 111 | z3 | 2026-12-29 |
