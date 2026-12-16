# Algebraic independence of Hecke–Mahler series and their derivatives at positive algebraic points

[![preprint DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25266884.svg)](https://doi.org/10.5281/zenodo.25266884)

Elias De Jesús — Independent Researcher
ORCID: [0009-0007-0190-9143](https://orcid.org/0009-0007-0190-9143)

Published on Zenodo: [doi:10.5281/zenodo.25266884](https://doi.org/10.5281/zenodo.25266884).
The PDF in this directory is byte-identical to the deposited file.

## Scope

For an irrational slope `θ ∈ (0,1)` let

    H_θ(z) = Σ_{j ≥ 0} ⌊jθ⌋ z^j ,    D = z d/dz ,

and let `G_s` collect the terms of `H_θ` whose index lies in a fixed class `s` modulo `e`.
The paper proves that for distinct pairs `(z_i, s_i)` with `z_i` real algebraic in `(0,1)`,
the values of all Euler derivatives `(D^r G_{s_i})(z_i)` are algebraically independent over
the algebraic numbers, provided the continued fraction denominators of `θ` satisfy
`log q_{k+1} = o(q_k)`. For values alone no growth hypothesis is needed. The proof uses only
the classical Subspace Theorem and never evaluates `H_θ` at a negative or nonreal point.

Splitting by residue classes recovers the values and first derivatives at `±x` from data at
the single positive point `x`, and gives a rank formula for the rational dilations
`{aθ}`. Using the Subspace Theorem with coefficients in the field of curve periods, the
paper deduces that `log2/log3` together with `H_γ(2/3)`, `H_γ(−2/3)`, `H_γ'(2/3)` and
`H_γ'(−2/3)` are algebraically independent over the algebraic numbers.

For quadratic `θ` the results over the algebraic numbers follow from work of Tanuma by
Fourier inversion and the dilation reduction; the paper states this and claims no novelty in
that range.

## Contents

    Hecke-Mahler-Residues.tex             self-contained pdfLaTeX source, embedded bibliography
    Hecke-Mahler-Residues.pdf             compiled manuscript, 15 pages
    ../../verification/check_residue.py   exact finite checks
    ../../verification/residue.txt        expected output of the above

## Reproduction

Build the manuscript with a standard TeX Live installation. No BibTeX, no external files,
no shell escape:

    pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode Hecke-Mahler-Residues.tex
    pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode Hecke-Mahler-Residues.tex
    pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode Hecke-Mahler-Residues.tex

Run the finite checks with Python 3.10 or later, standard library only, assertions enabled:

    cd ../../verification
    python3 -B check_residue.py > replay.txt
    diff -u residue.txt replay.txt

The check also runs as part of the repository suite, `python3 -B verification/run_all.py`.

The script verifies finite instances of the shift identity, the residue projection and the
isolation lemma in exact arithmetic, including the necessity of the correction at index zero
and cases where `n` and `e` are not coprime. These are checks of exact identities only; they
do not establish any independence statement, which rests on the proofs in the paper.

## Corrections

Corrections and counterexamples concerning this paper are welcome. Please open a
[GitHub issue](https://github.com/innerlightr-wq/sturmian-affine-transcendence/issues) or
write to the author at the address given in the manuscript, quoting the statement number and,
where relevant, a concrete instance.

## Status

Preprint. No application in this paper has been formally verified. The classical Subspace
Theorem and the relative statement over the field of curve periods are used as external
inputs; the external verification record cited in the paper concerns that external
declaration only, not the deductions made here.

## Citation

> Elias De Jesús. (2026). *Algebraic Independence of Hecke–Mahler Series and Their
> Derivatives at Positive Algebraic Points*. Zenodo.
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

## License

Creative Commons Attribution 4.0 International (CC BY 4.0). See
[../../LICENSES/CC-BY-4.0.txt](../../LICENSES/CC-BY-4.0.txt).
