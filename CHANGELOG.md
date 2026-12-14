# Changelog

## Unreleased

Initial public preparation of the manuscript *Transcendence of Sturmian affine
series and the critical width for rational powers* and its finite checks.

The manuscript is to be deposited on Zenodo first. No DOI, release or tag has
been created, and this repository has no remote yet.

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

### Verification

`verify_ternary.py` and its reference output were added, together with
`run_all.py`, which runs all four checks and compares them with their reference
files. The three earlier scripts and their outputs are unchanged.
