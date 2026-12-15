# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Elias De Jesús
"""Exact finite tests for the Lu–Zheng endpoint note. Use Python 3.10 or later.

Every test is exact rational or integer arithmetic. The checks cover the width
relations of Section 1, the mismatch bound of Lemma 5, the pair alignment of
equation (3), the telescoped identity (4) together with the divisibility by
q**N used in the case k = 0 of Lemma 6, the sign pattern of the powers of
lambda, and both identities of Remark 8, for a nonempty prefix of either
parity. The lifts are constructed separately for each finite word. The tests
provide no evidence for the existence of any infinite confined orbit and do not
verify the Subspace Theorem.
"""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def floor_root_multiple(k, m):
    """Floor of k*sqrt(m) for nonsquare positive m and signed integer k."""
    a = isqrt(m * k * k)
    return a if k >= 0 else -a - 1


def near_shift(H, m):
    """Minimize ||b*sqrt(m)|| over 1 <= b <= H, comparing exactly."""
    best = None
    for b in range(1, H + 1):
        nearest = (isqrt(4 * m * b * b) + 1) // 2
        # The error is a + c*sqrt(m), up to sign.
        a, c = -nearest, b
        if a + floor_root_multiple(c, m) < 0:
            a, c = -a, -c
        if best is None or a - a0 + floor_root_multiple(c - c0, m) < 0:
            best, a0, c0 = b, a, c
    return best


def rotation(m, top, offset, length):
    """Mechanical word of slope sqrt(m)-floor(sqrt(m)), with a boundary hit."""
    def value(j):
        k = j - offset
        result = (-floor_root_multiple(-k, m) if top
                  else floor_root_multiple(k, m))
        return result - k * isqrt(m)
    return [value(j+1) - value(j) for j in range(length)]


def scaled(word, a, b):
    """Return b**(len(word)-1) times the polynomial of word at a/b."""
    total, size = 0, 1
    for digit in reversed(word):
        total = a * total + digit * size
        size *= b
    return total


def finite_lifts(s, p, q):
    """Find integers z[0],...,z[L] satisfying p*z[i]+q*z[i+1]=s[i]."""
    L = len(s)
    modulus = q**L
    z = [(scaled(s, -q, p) * pow(p**L, -1, modulus)) % modulus]
    for digit in s:
        value, remainder = divmod(digit - p * z[-1], q)
        assert remainder == 0
        z.append(value)
    return z


def check(base, m, top, offset, prefix, N):
    p, q = base
    assert p > q >= 2 and gcd(p, q) == 1
    r = Fraction(q, p)
    W = (1 + r - r*r)/p
    assert 0 < W < 1 and q*W == r + r*r - r**3
    if base == (3, 2):
        assert W == Fraction(11, 27)
    if base == (5, 2):
        assert W == Fraction(31, 125)

    H = N // 8
    b = near_shift(H, m)
    d = 2 * b
    u = rotation(m, top, offset, N + b)
    assert set(u) <= {0, 1}
    errors = sum(u[j+b] != u[j] for j in range(N))
    assert errors <= 4 * ((N + H - 1) // H)

    h, A, first = prefix
    K = (N + d + 1) // 2
    block = [A + bit for bit in u[:K]]
    s = [A + first] * h + [v for v in block for _ in range(2)]
    e = [s[j+d] - s[j] for j in range(N)]
    assert sum(v != 0 for v in e) <= h + 2 * errors

    z = finite_lifts(s, p, q)
    # Equation (4) after multiplication by p**(N-1).
    Y = p * (z[d] - z[0])
    residual = Y * p**(N-1) - scaled(e, -q, p)
    assert residual == (-q)**N * (z[N+d] - z[N])
    # The divisibility by q**N used in the case k = 0 of Lemma 6.
    assert residual % q**N == 0

    # Powers of lambda = -q/p alternate in sign and are at most one in
    # modulus, so Lemma 6 must bound them in absolute value.
    for i in range(0, N, 17):
        assert ((-q)**i > 0) == (i % 2 == 0)
        assert abs(Fraction((-q)**i, p**i)) <= 1

    # Remark 8: pairing, and (2) telescoped from the index h of (3), both
    # after multiplication by p**(2*K-1).
    paired = scaled(s[h:], -q, p)
    assert paired == (p - q) * scaled(block, q*q, p*p)
    assert paired == p**(2*K) * z[h] - (-q)**(2*K) * z[h+2*K]


def main():
    if not __debug__:
        raise RuntimeError("Use normal Python mode with assertions enabled.")
    bases = [(3, 2), (4, 3), (5, 2), (7, 3), (7, 2), (7, 4), (11, 6), (13, 10)]
    prefixes = [(0, 0, 0), (1, -2, 1), (3, 1, 0), (4, -1, 1)]
    assert {h % 2 for h, _, _ in prefixes if h > 0} == {0, 1}
    count = 0
    for args in product(bases, [2, 3, 5], [False, True], [0, 17],
                        prefixes, [127, 300]):
        check(*args)
        count += 1
    print(f"Passed {count} exact finite tests across {len(bases)} bases.")


if __name__ == "__main__":
    main()
