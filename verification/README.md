# Reproducing the finite checks

These scripts accompany *Transcendence of Sturmian affine series and the critical width for rational powers* by Elias De Jesús. They use only the Python standard library. Extract all files into one directory. Run Python 3.10 or newer with assertions enabled. Reference output was produced with Python 3.12.16.

    python3 -B verify_affine.py
    python3 -B verify_flp.py
    python3 -B verify_additions.py

Each script should exit successfully. Compare the outputs to affine.txt, flp.txt and additions.txt respectively. On systems with a different line-ending convention, compare as text. The affine script imports two functions from verify_flp.py.

## Meaning of the checks

- verify_affine.py compares the signed coefficients of monomials in the slopes and translations in a finite version of equation (3). It also tests exact compositions, the commuting case, the example normalizations and both block alphabets.
- verify_flp.py checks balance and shift selection, divisibility, grouped errors, both arc endpoints, intervals that cross zero, missing observations, and a finite periodic example at 5/2.
- verify_additions.py checks the affine conjugacy on page 13 on every sign string of lengths 1 to 9. It also checks the divisibility behind the repetition argument on page 2, and the endpoint term when a last swapped pair is incomplete.

In the truncated test, let L be the compared length and Q the product for the first b letters. Assume E_0 = 0, E_L = ±1 and separated interchanges. The difference P_(b+L) − P_b − Q P_L includes the usual terms for complete swaps with j < L. Its remaining contribution is Q T_(L−1) E_L (c_1 − c_0). The infinite identity follows by the proof in the paper.

The test cases illustrate finite identities. They cannot validate a limiting argument, the Subspace Theorem, literature priority or correctness of the paper as a whole. No network access is required.


## Combined run and ternary term check

From this directory, run `python3 -B run_all.py` to test the three scripts above, `verify_ternary.py`, `verify_lu_zheng.py` and `check_residue.py`. Most cases follow the `verify_<name>.py` convention; the residue case is mapped explicitly to `check_residue.py` and `residue.txt`, the names under which it was deposited. The runner also works when called by path from another directory. It compares each result with its corresponding reference file and returns a nonzero status if any script fails or its output differs. The tests never overwrite the reference files.

The additional ternary test covers the first 4,096 indices with exact integers and fractions. For each j, the integer k given by `(3**j).bit_length() - 1` satisfies 2^k ≤ 3^j < 2^(k+1). Thus a_j = 3^(j−1)/2^k is at least 1/3 in the real absolute value, while its 3-adic valuation is j−1. The real series diverges and the 3-adic series converges. These observations do not by themselves imply transcendence.


## Companion note on negative rational powers

`verify_lu_zheng.py` accompanies `paper/lu-zheng/`, published as
[doi:10.5281/zenodo.25241486](https://doi.org/10.5281/zenodo.25241486). It
checks, in exact arithmetic and over eight bases with both Sturmian coding
conventions, the identities behind that note: the width relations
`W = (1+r−r²)/p` and `qW = r+r²−r³`; the short-shift bound `4⌈N/H⌉` on
mismatches; the construction of a doubled Sturmian word with a finite prefix;
the telescoped identity `Y − Σ e_i λ^i = p λ^N D_N` together with the
divisibility `q^N | Y` used in the empty case of Lemma 6; the alternating sign
pattern of the powers of `λ = −q/p`, which is why that lemma bounds them in
absolute value; and both identities of Remark 8, namely the pairing
`Σ (Du)_k(−r)^k = (1−r) Σ u_j (r²)^j` and equation (2) telescoped from the
index `h`, for a nonempty prefix of either parity.

The lifts are constructed separately for each finite word. These checks give no
evidence for the existence of any infinite confined orbit and do not verify the
Subspace Theorem.


## Companion check on Hecke–Mahler residue classes

`check_residue.py` accompanies `paper/hecke-mahler/`, published as
[doi:10.5281/zenodo.25266884](https://doi.org/10.5281/zenodo.25266884). At the
slope `log2/log3` it verifies, in exact arithmetic over nine convergents, three
points and five Euler orders: the exact exceptional indices of the shift by a
convergent denominator and the identity they satisfy; the residue projection for
every class with `e` in `{1,2,3,4,6}`, including the twelve tested pairs where
`n` and `e` share a factor; the necessity of the correction at index zero, shown
by a negative control that fails without it; and the isolation of a single slot
by the two congruences on the unimodular coordinates, over 715 coprime pairs.

These are checks of exact finite identities. They do not establish any
algebraic independence statement, which rests on the proofs in the paper.
