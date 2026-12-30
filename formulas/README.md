# Formulas: conventions

## The problem

Given side lengths s_0 ≥ s_1 ≥ … ≥ s_{n-1} > 0, L_n(s) is the side length of the smallest square
that contains n non-overlapping axis-parallel squares with these side lengths. The squares may be
translated but not rotated.

## Form of the formulas

- L_2 = L_3 = L_4 = s_0 + s_1 (classical), and L_1 = s_0.
- L_5 = max(s_0+s_1, s_2+s_3+s_4) and L_6 = max(s_0+s_1, s_2+s_3+s_4, s_1+s_4+s_5).
- For n ≥ 7,

    L_n = min over strategies X of max over the side sums of X
        = max( L_6, min over strategies X of max over the listed sums t of X of s(t) ),

  where each listed sum t is a set of indices and s(t) is the sum of the corresponding side lengths.
  The three sums of L_6 belong to the cost of every strategy, so they are factored out: a strategy
  lists the side sums of its cost other than these three, and other than any sum that is at most the
  maximum of L_6 and the strategy's other sums for every input. The cost of a strategy X is
  max(L_6, the listed sums of X).

## Files

- `Ln.md`: the formula, its status and credit, and every strategy with its terms, orders, placement and
  witness. For n = 10 and n = 11 the orders and placements are omitted, to keep the files small; they are in
  `L10.json` and `L11.json`.
- `Ln.json`: the complete data in machine-readable form; one strategy per line. The fields are
  described under "JSON schema" below.

To compute L_n for n ≥ 6, use the Python functions in `../circuits/`: `L6-UPL-001.py`, `L7-PL-001.py`, and
`Ln-PL-002.py` for 8 ≤ n ≤ 11.

## Notation

This catalogue writes L_n for the optimal side length; Papers I and II write it L_n^*. Indices of
squares start at 0 and follow the sorted order of the sides.

## Identifiers, names and families

Each strategy has three labels.

- **id**: `n.k`, for example `8.5`, `9.17`, `10.214`. The number k is the position of the strategy in
  the catalogue order, written without leading zeros (ids sort numerically).
- **name**: a short name that people use: `four`, `five`, `six`; `top`, `center`, `right` (Paper I);
  `alpha`, …, `psi` (Paper II, with the Greek letter in `symbol`); `nine1`, …, `nine150`;
  `ten1`, …, `ten1116`; `eleven1`, …, `eleven8218`. For n ≥ 9 the number in the name equals k in the id.
- **family**: a structural code `l-h-v-j`, computed from the strategy's orders as described below.

The ids, names and family codes of the strategies for a given n become permanent once three things are done: the list is
complete and proved to have the least possible number of strategies; every strategy is in the canonical orientation (see
"Canonical placements"); and the list is sorted in the catalogue order. This holds for every n ≤ 11, so these labels are
permanent from version 0.2.0 on. For n = 10 and n = 11 they differ from those in version 0.1.0.

Catalogue order: for n = 7 and n = 8, the order of Papers I and II; for n ≥ 9, family order (by l,
then h, then v, then j). The order of a file is a presentation only; every field can be used to
sort.

### Orders

A strategy is given by two separation orders on the squares: `H` lists the pairs (i, j) with square i
to the left of square j, and `V` the pairs with square i below square j. Every pair of squares is
ordered in at least one of the two. The cost of the strategy is the maximum of the sums of the sides
along chains of either order; the placement realizes both orders. The orders are oriented so that
square 1 lies to the right of square 0 and square 0 is as far down as possible (see "Canonical placements").

### Family codes

The family code of a strategy is `l-h-v-j`, four numbers separated by dashes, without leading zeros.
For a strategy with orders H and V:

- l is the largest number of squares in a chain of either order (equivalently, the cost when every
  side equals 1);
- h + 1 is the largest number of squares in a horizontal chain that contains square 0 (square 0 may
  lie in several horizontal chains; the largest one counts), so h counts the other squares of such a
  chain;
- v + 1 is the same for vertical chains that contain square 0;
- j numbers the strategies of the family `l-h-v` from 1, after sorting them by: the smaller of the
  two order heights; then the sorted list of terms with l squares; then the list of all terms, sorted
  by length and then lexicographically. Here "terms" means the strategy's listed terms.

For example, `3-2-2-1` is the first strategy of the family in which the longest chain has three
squares and square 0 lies in a horizontal chain of three and a vertical chain of three. Families are
ordered by l, then h, then v; within a family, by j.

## JSON schema

Formula level:

| field | meaning |
|---|---|
| `n` | the number of squares |
| `status`, `evidence` | `PROVED` for every formula here, and how it was proved |
| `minimality` | for n ≥ 9: `strategies`, the least number of strategies whose minimum is L_n, with its own `status` and `evidence` |
| `credit` | `by`, `reference` and, for results first published here, `date` (when the formula was found, as year-month-day). For n = 4 it is the word `classical`. |
| `placement_source` | where the placements come from |
| `witness_rule` | what a witness certifies and how the witnesses were chosen |
| `notes` | remarks |
| `strategies` | the list below |

Strategy level:

| field | meaning |
|---|---|
| `id` | permanent identifier `n.k` (see above) |
| `name` | permanent short name (see above) |
| `symbol` | the Greek letter, for n = 8 |
| `family` | the family code `l-h-v-j` |
| `terms` | lists of indices; each list is one sum of side lengths. For n ≥ 7 the cost of the strategy is max(L_6, the sums); for n ≤ 6 it is the maximum of the sums. |
| `orders` | `H` and `V`, lists of pairs (i, j): the separation pattern of the placement |
| `placement` | the lower-left corner of each square, in terms of L and the s_i: the packing itself. It is a packing for every sorted input and every L at least the strategy's cost. |
| `witness` | an integer side vector with distinct sides and greatest common divisor 1 at which this strategy is the only one of least cost and its cost exceeds L_{n-1} (exceptions carry a `note`); `null` for n = 4 |
| `note` | present only when something about the strategy needs explaining, for example a witness at which the cost equals L_{n-1} |

A witness shows that the strategy is needed: without it, the formula would give a larger value at the
witness. The strategy is also the unique optimal one of the catalogue there.

For n ≥ 9 the number of strategies is the least possible. This is a stronger statement than the existence of the
witnesses, because a shorter formula could use strategies that are not in the catalogue. It is proved by giving as many
side vectors as there are strategies, such that no strategy, in the catalogue or not, is optimal at two of them. Most of
these vectors for n = 9 and n = 10 are the listed witnesses.

## Canonical placements

Reflecting a packing, or exchanging the two axes, gives another packing of the same cost. Among these, the
catalogue uses the one in which square 1 lies to the right of square 0 and square 0 is as far down as possible
(heights are compared at the strategy's witness). This uses up all the symmetry, except in six strategies in
which square 1 lies both to the right of and above square 0 (10.272, 11.1768, 11.1977, 11.2321, 11.2736 and
11.3041): there the axes could still be exchanged, and one of the two choices is stored. In most strategies
square 0 has its lower-left corner at the origin; in some, for n ≥ 9, other squares lie below it or to its left.

The orders do not determine the coordinates. Square 0 is placed as far left and as low, and square 1 as far
right and as low, as the orders allow. Each remaining coordinate is either the longest chain of squares
before the square in that direction (a coordinate such as `s2+s3`) or the side L minus the longest chain
after it (`L-s5-s6`); the choice gives the shortest expressions among those that keep every pair of squares
separated. A coordinate written `max(…)` is the maximum of the listed sums. For n = 7 and n = 8 the
placements are those of Papers I and II, and the orders are read from them.
