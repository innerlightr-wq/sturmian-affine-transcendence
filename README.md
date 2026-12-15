# Transcendence of Sturmian affine series and the critical width for rational powers

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25209698.svg)](https://doi.org/10.5281/zenodo.25209698)
[![checks](https://github.com/innerlightr-wq/sturmian-affine-transcendence/actions/workflows/checks.yml/badge.svg)](https://github.com/innerlightr-wq/sturmian-affine-transcendence/actions/workflows/checks.yml)

**Elias De Jesús** · manuscript dated 14 December 2026

The manuscript is published in two places:

| Venue | Identifier |
| --- | --- |
| Zenodo | [doi:10.5281/zenodo.25209698](https://doi.org/10.5281/zenodo.25209698) |
| Hexagon Math | [hexagon:2612.02137v1](https://hexagonmath.org/2612.02137v1) |

Both carry the same 11-page manuscript; the Hexagon copy adds that venue's
identifier stamp to the first page.

For coprime integers `p > q ≥ 2` and every nonzero real `ξ`, the fractional
parts of `ξ(p/q)ⁿ` escape every closed arc of length `1/p` infinitely often.
This answers the all-positions question of Flatto, Lagarias and Pollington. The
first proof uses a transcendence criterion for two affine maps over a number
field composed in Sturmian order: at any place where their nonzero multipliers
contract on average, the limit is transcendental exactly when the maps do not
commute. The second proof is a finite estimate that tolerates missing
observations and gives, uniformly in the arc, an escape count through time `T`
growing faster than `log T`.

This repository holds the manuscript source and the exact finite computations
that accompany it.

## Run the checks

```
python3 -B verification/run_all.py
```

It runs all four scripts and compares each one's output with its reference file,
exiting non-zero if any script fails, its output differs, or assertions are
disabled.

## Contents

| Path | What it is |
| --- | --- |
| [`paper/main.tex`](paper/main.tex) | complete LaTeX source, self-contained |
| [`paper/Sturmian-Affine.pdf`](paper/Sturmian-Affine.pdf) | the manuscript, 11 pages |
| [`paper/lu-zheng/`](paper/lu-zheng/) | companion note *Negative rational powers at the Lu–Zheng width* (5 pages), source and PDF |
| [`verification/`](verification/) | the five check scripts, their reference outputs and [notes](verification/README.md) |
| [`LICENSE`](LICENSE) | the dual-licence statement (CC BY 4.0 for the paper, MIT for the code) |

## What the checks cover

| Script | Finite identities tested |
| --- | --- |
| [`verify_affine.py`](verification/verify_affine.py) | signed monomial coefficients in a finite form of equation (3), both signs of the swap; exact affine compositions; the commuting case and its common fixed point; the ternary and parity normalizations; both block alphabets |
| [`verify_flp.py`](verification/verify_flp.py) | balance and shift selection; divisibility; grouped errors; both arc endpoints; arcs crossing zero; missing observations; a finite periodic example at `5/2` |
| [`verify_additions.py`](verification/verify_additions.py) | the affine conjugacy `H(X) = 4X − 69/17` on every sign string of length 1 to 9; the divisibility behind the repetition comparison; the endpoint term when a final swapped pair is incomplete |
| [`verify_ternary.py`](verification/verify_ternary.py) | the ternary summands `3^(j−1)/2^⌊j log₂ 3⌋` for `j = 1..4096`: real bounds `1/3 < a_j < 2/3`, successive ratios `3/2` and `3/4`, and 3-adic valuation `j − 1` |
| [`verify_lu_zheng.py`](verification/verify_lu_zheng.py) | identities of the companion note over eight negative rational bases and both coding conventions: the width relations, the short-shift mismatch bound, the doubled-Sturmian construction, the telescoped identity and the pairing |

`verify_affine.py` imports two functions from `verify_flp.py`, so keep them in
the same directory.

**These are finite computations on explicit examples.** They illustrate
identities used in the proofs. They do not establish any limiting assertion, do
not stand in for the Subspace Theorem, and do not verify the manuscript. The
proofs are in the paper.

The ternary check is a repository addition: it is not part of the deposited
checks archive that accompanied the manuscript.

## Environment

Python 3.10 or newer, standard library only, assertions enabled (do not use
`-O` or set `PYTHONOPTIMIZE`). No network access is needed. Reference outputs
were produced with Python 3.12.16 and re-checked with 3.14.7; the arithmetic is
exact, so the output is interpreter-independent.

## Building the paper

Requires pdfLaTeX with a standard TeX Live installation (`fontenc`, `lmodern`,
`amsmath`, `amssymb`, `amsthm`, `microtype`, `geometry`, `xcolor`, `fancyhdr`,
`booktabs`, `hyperref`). There are no figures and the bibliography is embedded,
so no BibTeX or Biber run is needed.

```
mkdir -p paper/build
pdflatex -no-shell-escape -output-directory=paper/build paper/main.tex
pdflatex -no-shell-escape -output-directory=paper/build paper/main.tex
pdflatex -no-shell-escape -output-directory=paper/build paper/main.tex
cp paper/build/main.pdf paper/Sturmian-Affine.pdf
```

The companion note builds the same way:

```
mkdir -p paper/lu-zheng/build
pdflatex -no-shell-escape -output-directory=paper/lu-zheng/build paper/lu-zheng/main.tex
pdflatex -no-shell-escape -output-directory=paper/lu-zheng/build paper/lu-zheng/main.tex
pdflatex -no-shell-escape -output-directory=paper/lu-zheng/build paper/lu-zheng/main.tex
cp paper/lu-zheng/build/main.pdf paper/lu-zheng/Lu-Zheng-Endpoint.pdf
```

Three passes settle the cross-references. `paper/build/` is disposable and is
ignored by Git. The class is `amsart` at 11pt with 1.15in margins and
right-aligned equation numbers, matching the author's other papers; a build with
shell escape disabled prints one benign `epstopdf` notice, since no EPS figures
are present.

## Scope

The manuscript proves what is stated above and nothing more. In particular it
does **not** resolve Mahler's width-`1/2` problem at `3/2` (the width there lies
outside the result), it does **not** prove convergence of general Collatz
orbits, and the escape count of Corollary 8 is asymptotic — it asserts neither a
positive lower density nor a fixed escape distance.

This work has not been peer reviewed, and nothing here is machine-checked in a
proof assistant.

## Citation

Cite the manuscript, not this repository:

> Elias De Jesús. (2026). *Transcendence of Sturmian Affine Series and the
> Critical Width for Rational Powers*. Zenodo.
> <https://doi.org/10.5281/zenodo.25209698>

```bibtex
@misc{DeJesus2026SturmianAffine,
  author       = {De Jes\'us, Elias},
  title        = {Transcendence of {S}turmian Affine Series and the
                  Critical Width for Rational Powers},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25209698},
  url          = {https://doi.org/10.5281/zenodo.25209698}
}
```

`10.5281/zenodo.25209698` is the DOI of this version. The concept DOI
`10.5281/zenodo.25209697` always resolves to the latest version. The same
manuscript is also available as `hexagon:2612.02137v1` at
<https://hexagonmath.org/2612.02137v1>.

[`CITATION.cff`](CITATION.cff) carries the same metadata in machine-readable
form.

## Licensing

Two licences apply, split by directory. Copyright (c) 2026 Elias De Jesús.

| Material | Licence |
| --- | --- |
| `paper/main.tex`, `paper/Sturmian-Affine.pdf` | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |
| `paper/lu-zheng/main.tex`, `paper/lu-zheng/Lu-Zheng-Endpoint.pdf` | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |
| `verification/*.py` and their recorded outputs | [MIT](LICENSES/MIT.txt) |
| `README.md`, `CHANGELOG.md`, `CITATION.cff`, workflow | CC BY 4.0 |

Each directory carries its own `LICENSE` note and every script carries an SPDX
identifier. See [LICENSE](LICENSE) for the full statement. No third-party
material is redistributed here; cited works remain under their own terms.

## Status

The manuscript is published on Zenodo and in Hexagon Math; this repository is
the supporting material. The Zenodo record carries the PDF, so the LaTeX source
and the verification scripts are distributed here. See [CHANGELOG.md](CHANGELOG.md).
