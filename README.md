# Proof of Barker's conjecture for OEIS A226136

Kimberling lists the rational numbers in generations: start from 1, apply the maps x ↦ x + 1 and x ↦ −1/x to every number of the previous generation, and keep only the numbers that have not appeared before. [A226136](https://oeis.org/A226136) gives the position a(n) of each positive integer n in this list: 1, 2, 4, 7, 10, 15, 22, 32, 47, 69, ...

Colin Barker conjectured that a(n) = a(n−1) + a(n−3) for n ≥ 7, with generating function x(1 + x)(1 + x²)² / (1 − x − x³). This repository holds a proof of the conjecture, together with the generating function of the generation sizes ([A226275](https://oeis.org/A226275)).

The key fact: a rational x > 1 whose backward continued fraction is [[c₁, ..., cₘ]], with every cⱼ ≥ 2, first appears in generation c₁ + ⋯ + cₘ + m − 1. (A backward continued fraction writes x as c₁ − 1/(c₂ − 1/(⋯ − 1/cₘ)), with minus signs where the usual continued fraction has plus signs.)

## Contents

- **The paper:** [`tex/a226136.pdf`](tex/a226136.pdf), built from the LaTeX source [`tex/a226136.tex`](tex/a226136.tex).
- **The guided proof:** [`html/index.html`](html/index.html), published at https://charlesreid1.github.io/A226136/, an interactive web page that walks through the proof step by step, links each step to its page in the paper, and recomputes the generations in the browser to test every claim.
- **The b-file:** [`data/b226136.txt`](data/b226136.txt), a(n) for n = 1 to 1000 in the OEIS b-file format (one `n a(n)` pair per line).
- **The Python scripts:** in [`python/`](python/), each a standalone check of a number in the paper.
  - [`a226136.py`](python/a226136.py): builds the generations through g(34) and checks that the integer n comes first in g(n), and where both recurrences hold and fail.
  - [`four_types.py`](python/four_types.py): checks the paper's four-type rule (which children of each node are new) against the real generations through g(30). It reports one violation, the node 0 of type B, which is the exception the paper's Definition 2 names.
  - [`cf.py`](python/cf.py): checks the continued-fraction description of each number's first generation against the real generations through g(30).
  - [`bfile.py`](python/bfile.py): computes a(n) for n = 1 to 1000 from the generating function, checks it against the generations for n ≤ 34, and writes `data/b226136.txt`.
  - [`screen.py`](python/screen.py): screens the related trees listed in [A226080](https://oeis.org/A226080) for linear recurrences in their generation sizes (takes about 8 minutes).
  - [`check_a242364.py`](python/check_a242364.py): checks Kimberling's counting conjectures in [A242364](https://oeis.org/A242364) and [A242365](https://oeis.org/A242365) through row 31.

## Running the checks

The scripts need only Python 3 and its standard library. Run them from any directory:

```
python3 python/a226136.py
python3 python/four_types.py
python3 python/cf.py
python3 python/bfile.py
python3 python/screen.py
python3 python/check_a242364.py
```

## Building the paper

The paper builds with pdfLaTeX and biber through latexmk, which writes intermediate files to `tex/build/` and the PDF next to the source:

```
cd tex
latexmk -r latexmkrc a226136.tex
```

The Pages workflow, `.github/workflows/pages.yml`, publishes `html/` as the site root with `tex/a226136.pdf` beside it, so a rebuilt PDF goes live on the next push to main.

## Author

Charles (Chaz) Reid. In memory of Colin Barker (passed away February 4, 2023), Associate Editor of the OEIS.
