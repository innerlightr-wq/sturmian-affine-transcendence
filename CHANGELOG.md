# Changelog

## Unreleased

### Added — preprint on Hecke–Mahler series at positive algebraic points

**Preprint:** Elias De Jesús (2026), *Algebraic Independence of Hecke–Mahler
Series and Their Derivatives at Positive Algebraic Points*, Zenodo,
<https://doi.org/10.5281/zenodo.25266884>. Licensed CC BY 4.0. The PDF in
`paper/hecke-mahler/` is byte-identical to the deposited file
(sha256 `6bf446f7ef5dcb89f7157933390dfe5918f4dc8a831a864548a6b3608a5e1cdc`, 584111 bytes).

`paper/hecke-mahler/` contains the preprint (15 pages, CC BY 4.0) and its
self-contained LaTeX source. For an irrational slope `θ` in `(0,1)`, writing
`H_θ(z) = Σ ⌊jθ⌋zʲ` and letting `G_s` collect the terms whose index lies in a
fixed class `s` modulo `e`, it proves joint algebraic independence of the
residue-class series and all their Euler derivatives at distinct positive
algebraic points of `(0,1)`. Values alone are covered for every irrational
slope; the derivative result assumes `log q_{k+1} = o(q_k)`. Theorems 1 to 3
use the classical Subspace Theorem, and Theorem 4, adjoining `γ = log 2/log 3`,
also assumes the relative theorem over the field of curve periods. The paper
relates this to §5 of the main manuscript and records that for quadratic slopes
the conclusions over the algebraic numbers follow from work of Tanuma.

`verification/check_residue.py` and `verification/residue.txt` were added, and
`residue` appended to `CASES` in `verification/run_all.py` with an explicit
script mapping, since this check keeps the name it was deposited under. All six
checks pass.

### Changed

The README is reorganised around three papers, with a combined index, the new
DOI badge, citation and BibTeX entry, a section relating the preprint to §5 of
the manuscript, and an invitation to raise corrections through GitHub Issues.
The two-paper critical-width comparison is preserved as its own section.
`CITATION.cff` records the preprint under `identifiers` and `references`, with
the repository title and description updated; the preferred citation, the
manuscript's identifiers and the Lu–Zheng entry are unchanged. The licence
statement lists the preprint's source, PDF and README under CC BY 4.0.

## v1.1.0 — 15 December 2026

### Added — companion note on negative rational powers

**Companion note:** Elias De Jesús (2026), *Negative Rational Powers at the
Lu–Zheng Width*, Zenodo, <https://doi.org/10.5281/zenodo.25241486>. The concept
DOI <https://doi.org/10.5281/zenodo.25241485> resolves to the latest version.
Licensed CC BY 4.0. The PDF in `paper/lu-zheng/` is byte-identical to the
deposited file (sha256 `f6d7eeed8f9d21116d37742c6497e3c82dcfb7873208f1dcfa19fffabd3a3d56`,
421,681 bytes).

`paper/lu-zheng/` contains *Negative rational powers at the Lu–Zheng width*
(5 pages, CC BY 4.0), a standalone note proving that for coprime `p > q ≥ 2`
and every real `ξ ≠ 0` the orbit of `ξ(−p/q)ⁿ` modulo one leaves every closed
arc of length `(1+r−r²)/p` infinitely often, with `r = q/p`. At `−3/2` this is
the width `11/27`. It answers, for rational bases, the question Lu and Zheng
raise after Theorem 1.4 of *Alternating geometric progressions modulo one and
Sturmian words*; they settle the integer-base case, where the width is attained.

The proof uses their classification of the extremal words, a short-shift
estimate adapted from §7 of the main paper, and one application of Schlickewei's
Subspace Theorem to a sparse telescoped sum. No theorem of the main paper is
assumed. The hypothesis `q ≥ 2` is used in two places, and the argument is
silent for negative integer bases, where Lu and Zheng showed the width is
attained.

`verification/verify_lu_zheng.py` and `verification/lu_zheng.txt` were added and
`lu_zheng` appended to `CASES` in `verification/run_all.py`; all five checks
pass.

### Changed

The README presents both papers as related works, with the new DOI badge,
citation, BibTeX entry and a summary of how the positive-base and negative-base
critical widths relate. `CITATION.cff` records the note's version and concept
DOIs under `identifiers` and the note itself under `references`; the preferred
citation and the manuscript's own identifiers are unchanged. The licence
statement now lists the note's source and PDF under CC BY 4.0.

### Fixed — corrections to the note before deposit

Three defects in the first draft of the note were corrected, none of which
changed the statement of Theorem 1 or any equation number. In Lemma 6 the
powers of `λ = −q/p` alternate in sign, so the step concluding `a₀ = 0` now
uses `|λ^{i_j}| ≤ 1`; the bound `e^{−γN}` on the product of the forms is
converted into the power of the sup norm that the Subspace Theorem requires;
and the family over which the number of terms is minimised is stated
explicitly. Remark 8 invoked the telescoped identity with `d = 0`, which makes
every difference vanish, and now telescopes equation (2) from the index `h`
instead. The claim that `q ≥ 2` is used once was withdrawn: it is used in
Lemma 2 and in equation (5).

The original manuscript, its PDF, its identifiers and its publication history
are unchanged.

## v1.0.0 — 14 December 2026

First public release, accompanying the published manuscript.

**Manuscript:** Elias De Jesús (2026), *Transcendence of Sturmian Affine Series
and the Critical Width for Rational Powers*, Zenodo,
<https://doi.org/10.5281/zenodo.25209698>. The concept DOI
`10.5281/zenodo.25209697` resolves to the latest version. The PDF in `paper/`
is byte-identical to the file deposited on Zenodo.

The same manuscript is published in Hexagon Math as `hexagon:2612.02137v1`
(<https://hexagonmath.org/2612.02137v1>, math.NT, CC BY 4.0). That copy is the
same 11 pages with the venue's identifier stamp added to the first page; the
text is otherwise identical.

The Zenodo record carries the PDF only, so the LaTeX source and the
verification scripts are distributed from this repository.

### Corrections since the 14 December 2026 build

* **Ternary specialization (Section 8).** The claim that the real summands tend
  to `1/3` was wrong. With `k = ⌊j log₂ 3⌋` one has `2^k ≤ 3^j < 2^(k+1)`, so
  each summand `3^(j−1)/2^k` lies strictly between `1/3` and `2/3`; the
  successive ratios are `3/2` and `3/4` and the terms do not converge. The text
  now reads that the identity and transcendence assertion hold in `ℚ₃` and that,
  in the real absolute value, each summand is at least `1/3`, so the series
  diverges. The formula and the 3-adic conclusion are unchanged.
* **Lemma 4.** The step bounding two exceptional starts is restated with
  `d = |j − i|` to remove a sign ambiguity: if `0 < d ≤ b` then
  `|U_j − U_i| ≥ ‖dα‖ ≥ η` by the record property. `‖·‖` is the distance to the
  nearest integer, as defined in the same proof.
* **Credit to Ralf Stephan.** The earlier text cited one preprint. Both are now
  cited: the certificates paper (Theorem 7.17, thirty windows at five bases with
  `p > q²`) and the September follow-up (Theorems A–C), which replaces that table
  by a closed-form criterion on `{(p − q)s}` settling a set of positions of
  measure `1 − 2q²/(p(p+q))`, with explicit first-escape times for
  `0 < L ≤ ξ ≤ X`. The underlying escape criteria are credited to Flatto,
  Lagarias and Pollington (Theorem 3.4) and Bugeaud (Lemma 1), as that author
  records. The passage notes that two open intervals of positions stay outside
  the criterion, so the all-positions statement is not reached, and distinguishes
  those first-escape bounds from the asymptotic count of Corollary 8.
* **Bibliography** grew from 18 to 19 entries and its item spacing was reduced so
  that it still fits one page. The paper remains 14 pages.
* The historical credit to Justin Bondurant-David in Section 8, including the
  distinction between his unconditional irrationality result and his conditional
  transcendence corollary, is unchanged.

### Page 2, historical comparison

The comparison with Stephan's follow-up is now stated entirely in the
coordinate it belongs to. His depth-one criterion covers a subset of the
parameter space `{(p − q)s} ∈ [0,1)` of measure `1 − 2q²/(p(p+q))`, which is
his Corollary 3.8; the earlier wording attributed that measure to positions.
The two excluded open intervals lie in that parameter and become `2(p − q)`
intervals in the position itself, six at `5/2`, and criteria of larger depth
cover further values. The distinction from the all-positions theorem proved
here, and from the asymptotic escape count of Corollary 8, is unchanged.

### Licensing

Dual licensing was made explicit. The manuscript and its LaTeX source are under
CC BY 4.0; the verification scripts and their recorded outputs are under MIT.
Full texts are in `LICENSES/`, each directory carries a `LICENSE` note, every
script carries an SPDX identifier, and `CITATION.cff` declares both. Copyright
(c) 2026 Elias De Jesús.

### Presentation

The manuscript was reformatted to the author's usual house style: `amsart` at
11pt with `reqno`, 1.15in margins, `blue!55!black` links, citations and
cross-references, amsart title block with abstract, MSC 2020 classification and
keywords, small-caps section headings, run-in bold subsections and amsart
bibliography styling. The previous teal `fancyhdr` decoration, the custom
sectioning macros and the manual page breaks were removed, so pagination is now
natural: the paper sets in 11 pages rather than 14.

This is a presentation change only. All mathematical content is unchanged, and
this was checked rather than assumed: the word multiset of the extracted text
is identical apart from the old page footer, the title case and hyphenation
artefacts; the nine numbered results keep the numbers 1 to 9 with the same
names; the tagged equations (1) to (11), the citation labels [1] to [19] and
the nine section numbers are unchanged; and no cross-reference is unresolved.

### Verification

`verify_ternary.py` and its reference output were added, together with
`run_all.py`, which runs all four checks and compares them with their reference
files. The three earlier scripts and their outputs are unchanged.
