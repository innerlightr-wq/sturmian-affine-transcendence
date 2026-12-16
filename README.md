# Sturmian Series, Rational Powers and Hecke–Mahler Values

[![manuscript DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25209698.svg)](https://doi.org/10.5281/zenodo.25209698)
[![companion note DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25241486.svg)](https://doi.org/10.5281/zenodo.25241486)
[![Hecke–Mahler preprint DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25266884.svg)](https://doi.org/10.5281/zenodo.25266884)
[![checks](https://github.com/innerlightr-wq/sturmian-affine-transcendence/actions/workflows/checks.yml/badge.svg)](https://github.com/innerlightr-wq/sturmian-affine-transcendence/actions/workflows/checks.yml)

**Elias De Jesús**

This repository holds three papers and the exact finite computations that
accompany them. Two ask how narrowly the fractional parts of a rational power
can be confined; the third studies the Hecke–Mahler series that appear in §5 of
the first.

| Paper | Pages | Record |
| --- | --- | --- |
| [*Transcendence of Sturmian affine series and the critical width for rational powers*](paper/Sturmian-Affine.pdf) | 11 | [doi:10.5281/zenodo.25209698](https://doi.org/10.5281/zenodo.25209698) |
| [*Negative rational powers at the Lu–Zheng width*](paper/lu-zheng/Lu-Zheng-Endpoint.pdf) | 5 | [doi:10.5281/zenodo.25241486](https://doi.org/10.5281/zenodo.25241486) |
| [*Algebraic independence of Hecke–Mahler series and their derivatives at positive algebraic points*](paper/hecke-mahler/Hecke-Mahler-Residues.pdf) | 15 | [doi:10.5281/zenodo.25266884](https://doi.org/10.5281/zenodo.25266884) |

### The two critical-width papers

| Paper | Base | Critical width | Record |
| --- | --- | --- | --- |
| [*Transcendence of Sturmian affine series and the critical width for rational powers*](paper/Sturmian-Affine.pdf) — 11 pages, 14 December 2026 | `p/q` | `1/p` | [doi:10.5281/zenodo.25209698](https://doi.org/10.5281/zenodo.25209698) |
| [*Negative rational powers at the Lu–Zheng width*](paper/lu-zheng/Lu-Zheng-Endpoint.pdf) — 5 pages, 15 December 2026 | `−p/q` | `(1+r−r²)/p` | [doi:10.5281/zenodo.25241486](https://doi.org/10.5281/zenodo.25241486) |

## The manuscript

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

## The companion note

For coprime `p > q ≥ 2`, `r = q/p` and `B = −p/q`, Lu and Zheng proved that the
fractional parts of `ξBⁿ` lie in no interval shorter than `W = (1+r−r²)/p`, and
asked whether an interval of exactly that length can contain them. The note
answers that question: for every real `ξ ≠ 0` the orbit leaves every closed arc
of length `W` infinitely often. At `B = −3/2` the width is `11/27`.

The proof quotes Lu and Zheng's classification of the extremal words, which
forces a doubled Sturmian word after a finite prefix, adds a short-shift
estimate, and applies Schlickewei's Subspace Theorem to a sparse telescoped sum.
No theorem of the manuscript is assumed.

### How the two results relate

The same base data `p > q ≥ 2` with opposite signs. For the positive base `p/q`
the critical width is `1/p`; for the negative base `−p/q` it is `(1+r−r²)/p`,
strictly larger because `r(1−r) > 0`. At `(p,q) = (3,2)` the two widths are
`1/3` and `11/27`.

Both proofs route confinement through a Sturmian word and finish with the
Subspace Theorem, and the note reuses the short-shift estimate of §7 of the
manuscript. They differ in the symbolic input: a positive base yields a Sturmian
word directly, while a negative base yields a *doubled* Sturmian word, by Lu and
Zheng's classification. Both results assume `q ≥ 2`. For integer bases
confinement is possible, and for negative integer bases `−b` Lu and Zheng
exhibit irrational `ξ` whose orbit attains the width `b⁻¹+b⁻²−b⁻³`.

## The Hecke–Mahler preprint

§5 of the first paper, *Sturmian power series and Hecke–Mahler values*, proves
that a single Sturmian power series `Σ wₙzⁿ`, and more generally the two-variable
specialization `Ξ_w(x,y)`, is transcendental at algebraic arguments. The third
paper takes up the series themselves and asks a joint question.

For an irrational slope `θ ∈ (0,1)` write `H_θ(z) = Σ_{j≥0} ⌊jθ⌋zʲ` and let `G_s`
collect the terms whose index lies in a fixed class `s` modulo `e`. The paper
studies the joint algebraic independence of these residue-class series, and of
all their Euler derivatives `D = z d/dz`, at distinct **positive** algebraic
points in `(0,1)`. Splitting by residue class recovers the values and first
derivatives at `±x` from data at the single positive point `x`, and yields a
rank formula for the rational dilations `{aθ}`.

Values alone are covered for **every** irrational slope in `(0,1)`. The
derivative result assumes `log q_{k+1} = o(q_k)` on the continued fraction
denominators of `θ`. Theorems 1–3 use the classical Subspace Theorem. Theorem 4,
which adjoins `γ = log 2 / log 3` to the four values and first derivatives at
`±2/3`, assumes in addition the relative Subspace Theorem with coefficients in
the field of curve periods.

For quadratic `θ` the conclusions over the algebraic numbers follow from work of
Tanuma by Fourier inversion and the dilation reduction; the paper says so and
claims no novelty in that range. See
[`paper/hecke-mahler/README.md`](paper/hecke-mahler/README.md) for the sources,
the build commands and the finite check.

## Run the checks

```
python3 -B verification/run_all.py
```

It runs all six scripts and compares each one's output with its reference file,
exiting non-zero if any script fails, its output differs, or assertions are
disabled.

## Contents

| Path | What it is |
| --- | --- |
| [`paper/main.tex`](paper/main.tex) | complete LaTeX source, self-contained |
| [`paper/Sturmian-Affine.pdf`](paper/Sturmian-Affine.pdf) | the manuscript, 11 pages |
| [`paper/lu-zheng/main.tex`](paper/lu-zheng/main.tex) | LaTeX source of the companion note, self-contained |
| [`paper/lu-zheng/Lu-Zheng-Endpoint.pdf`](paper/lu-zheng/Lu-Zheng-Endpoint.pdf) | the companion note, 5 pages, as deposited |
| [`paper/hecke-mahler/Hecke-Mahler-Residues.tex`](paper/hecke-mahler/Hecke-Mahler-Residues.tex) | LaTeX source of the Hecke–Mahler preprint, self-contained |
| [`paper/hecke-mahler/Hecke-Mahler-Residues.pdf`](paper/hecke-mahler/Hecke-Mahler-Residues.pdf) | the Hecke–Mahler preprint, 15 pages, as deposited |
| [`verification/`](verification/) | the six check scripts, their reference outputs and [notes](verification/README.md) |
| [`LICENSE`](LICENSE) | the dual-licence statement (CC BY 4.0 for the paper, MIT for the code) |

## What the checks cover

| Script | Finite identities tested |
| --- | --- |
| [`verify_affine.py`](verification/verify_affine.py) | signed monomial coefficients in a finite form of equation (3), both signs of the swap; exact affine compositions; the commuting case and its common fixed point; the ternary and parity normalizations; both block alphabets |
| [`verify_flp.py`](verification/verify_flp.py) | balance and shift selection; divisibility; grouped errors; both arc endpoints; arcs crossing zero; missing observations; a finite periodic example at `5/2` |
| [`verify_additions.py`](verification/verify_additions.py) | the affine conjugacy `H(X) = 4X − 69/17` on every sign string of length 1 to 9; the divisibility behind the repetition comparison; the endpoint term when a final swapped pair is incomplete |
| [`verify_ternary.py`](verification/verify_ternary.py) | the ternary summands `3^(j−1)/2^⌊j log₂ 3⌋` for `j = 1..4096`: real bounds `1/3 < a_j < 2/3`, successive ratios `3/2` and `3/4`, and 3-adic valuation `j − 1` |
| [`verify_lu_zheng.py`](verification/verify_lu_zheng.py) | identities of the companion note over eight negative rational bases and both coding conventions: the width relations, the short-shift mismatch bound, the doubled-Sturmian construction, the telescoped identity with the divisibility used in its empty case, the alternating sign pattern of the powers of `λ`, and both identities of Remark 8 |
| [`check_residue.py`](verification/check_residue.py) | identities of the Hecke–Mahler preprint at the slope `log2/log3`: the exact exceptional indices of the shift, the residue projection for every class with `e ≤ 6`, including cases where `n` and `e` share a factor, the necessity of the correction at index zero, and the isolation of a single slot by the two congruences |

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

The Hecke–Mahler preprint builds from its own directory:

```
cd paper/hecke-mahler
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode Hecke-Mahler-Residues.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode Hecke-Mahler-Residues.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode Hecke-Mahler-Residues.tex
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

The Hecke–Mahler preprint proves the statements listed above under the
hypotheses named there, and nothing further; the complex case and the full rank
classification are not claimed.

None of this work has been peer reviewed, and nothing here is machine-checked in
a proof assistant. The external formalisation cited in the Hecke–Mahler preprint
concerns that external declaration only, not the deductions of the preprint.

## Citation

Cite the papers, not this repository.

### The manuscript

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

### The companion note

> Elias De Jesús. (2026). *Negative Rational Powers at the Lu–Zheng Width*.
> Zenodo. <https://doi.org/10.5281/zenodo.25241486>

```bibtex
@misc{DeJesus2026LuZhengWidth,
  author       = {De Jes\'us, Elias},
  title        = {Negative Rational Powers at the {L}u--{Z}heng Width},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25241486},
  url          = {https://doi.org/10.5281/zenodo.25241486}
}
```

`10.5281/zenodo.25241486` is the DOI of this version; the concept DOI
`10.5281/zenodo.25241485` always resolves to the latest version. The note is
published on Zenodo and in this repository only.

### The Hecke–Mahler preprint

> Elias De Jesús. (2026). *Algebraic Independence of Hecke–Mahler Series and
> Their Derivatives at Positive Algebraic Points*. Zenodo.
> <https://doi.org/10.5281/zenodo.25266884>

```bibtex
@misc{DeJesus2026HeckeMahlerResidues,
  author       = {De Jes\'us, Elias},
  title        = {Algebraic Independence of {H}ecke--{M}ahler Series and Their
                  Derivatives at Positive Algebraic Points},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25266884},
  url          = {https://doi.org/10.5281/zenodo.25266884}
}
```

`10.5281/zenodo.25266884` is the DOI of this version. The preprint is published
on Zenodo and in this repository; its
[sources](paper/hecke-mahler/Hecke-Mahler-Residues.tex) and its
[finite check](verification/check_residue.py) are here.

[`CITATION.cff`](CITATION.cff) carries the same metadata in machine-readable
form.

## Licensing

Two licences apply, split by directory. Copyright (c) 2026 Elias De Jesús.

| Material | Licence |
| --- | --- |
| `paper/main.tex`, `paper/Sturmian-Affine.pdf` | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |
| `paper/lu-zheng/main.tex`, `paper/lu-zheng/Lu-Zheng-Endpoint.pdf` | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |
| `paper/hecke-mahler/Hecke-Mahler-Residues.tex`, `paper/hecke-mahler/Hecke-Mahler-Residues.pdf`, `paper/hecke-mahler/README.md` | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |
| `verification/*.py` and their recorded outputs | [MIT](LICENSES/MIT.txt) |
| `README.md`, `CHANGELOG.md`, `CITATION.cff`, workflow | CC BY 4.0 |

Each directory carries its own `LICENSE` note and every script carries an SPDX
identifier. See [LICENSE](LICENSE) for the full statement. No third-party
material is redistributed here; cited works remain under their own terms.

## Status

The manuscript is published on Zenodo and in Hexagon Math, and the companion
note and the Hecke–Mahler preprint on Zenodo; this repository is the supporting
material. Each Zenodo record carries only its PDF, so the LaTeX sources and the
verification scripts are distributed here. The PDFs in `paper/lu-zheng/` and
`paper/hecke-mahler/` are byte-identical to the deposited files. See
[CHANGELOG.md](CHANGELOG.md).

Corrections and questions on any of the three papers are welcome through
[GitHub Issues](https://github.com/innerlightr-wq/sturmian-affine-transcendence/issues).
