# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Elias De Jesús
"""Exact finite checks of the ternary summands for the real and 3-adic norms.

For k = floor(log2(3**j)), the real summand is 3**(j-1)/2**k.
Successive ratios of real summands are 3/2 or 3/4. Since the real
summands are bounded below by 1/3, there is no real limit. At the
prime 3, the valuation is j-1 because the denominator is a power of 2.
These tests examine a finite range only.
"""
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def verify(count=4096):
    previous = None
    numerator = 1
    ratios = set()
    for j in range(1, count + 1):
        power = 3 * numerator
        k = power.bit_length() - 1
        denominator = 1 << k
        assert denominator <= power < 2 * denominator
        assert denominator < 3 * numerator < 2 * denominator
        assert denominator % 3 and numerator == 3 ** (j - 1)
        term = Fraction(numerator, denominator)
        if previous is not None:
            ratio = term / previous
            assert ratio in (Fraction(3, 2), Fraction(3, 4))
            ratios.add(ratio)
        previous, numerator = term, power
    assert len(ratios) == 2
    print(f"Ternary terms checked for j = 1..{count}.")
    print("Real bounds 1/3 < a_j < 2/3. Ratios 3/4 and 3/2. Valuation v_3(a_j) = j-1.")


if __name__ == "__main__":
    verify()
