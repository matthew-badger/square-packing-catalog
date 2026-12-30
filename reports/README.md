# Reports

Technical reports that accompany the catalog. Each report is a PDF with its LaTeX source.

| No. | Title | Date | Catalog version | Files |
|---|---|---|---|---|
| 1 | Exact formulas for optimal axis-parallel packing of nine, ten, and eleven squares | 2026-12-30 | 0.2.0 | `Report_No_1_Nine_Ten_Eleven_Squares.pdf`, `.tex` |

**Report No. 1** covers the formulas for n = 9, 10 and 11 in `formulas/`. It shows examples of strategies and
explains how the formulas were found, how they were proved complete, and why the lists cannot be shortened. It
then describes the circuits in `circuits/` and why their sizes matter for complexity theory.

## How to cite

Matthew Badger, *Exact formulas for optimal axis-parallel packing of nine, ten, and eleven squares*, Technical
Report No. 1, square-packing-catalog version 0.2.0, Zenodo, 2026,
[doi:10.5281/zenodo.25615943](https://doi.org/10.5281/zenodo.25615943).

## Source

The `.tex` file needs no other files. It compiles with pdflatex and standard LaTeX packages. Starting from
scratch, run pdflatex three times to settle the references, or use `latexmk -pdf`.

## License

The reports are licensed under CC BY 4.0 (`../LICENSE-DATA`).
