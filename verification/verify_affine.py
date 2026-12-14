# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Elias De Jesús
"""Finite identity checks for Sturmian-Affine-Transcendence.tex. Python 3.9+."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt
from verify_flp import balanced, pref

if not __debug__:
    raise RuntimeError("Run without -O so that all checks are enabled.")

def clean(d):
    return {k: v for k, v in d.items() if v}

def formal(w, K, b):
    """Compare signed coefficients of b0^u b1^v c_i for every eligible shift."""
    L = len(w) - b
    a = K[b]
    E = [K[i+b] - K[i] - a for i in range(L+1)]
    J = [i for i, e in enumerate(E) if e]
    if E[-1] or not J or any(y - x <= b for x, y in zip(J, J[1:])):
        return None
    sign = E[J[0]]
    if abs(sign) != 1 or set(E) != {0, sign}:
        return None
    assert E[0] == E[L] == 0
    # Left side P_(L+b)-P_b-T_b P_L
    lhs = defaultdict(int)
    for i in range(b, b+L):
        lhs[i-K[i], K[i], w[i]] += 1
    for i in range(L):
        lhs[b-a+i-K[i], a+K[i], w[i]] -= 1
    # Right side sign * Delta * T_b * sum T_(j-1)
    rhs = defaultdict(int)
    pair = (0, 1) if sign == 1 else (1, 0)
    for j in J:
        assert tuple(w[j-1:j+1]) == pair
        assert tuple(w[j-1+b:j+1+b]) == pair[::-1]
        u, v = b-a+j-1-K[j-1], a+K[j-1]
        rhs[u, v, 1] += sign
        rhs[u+1, v, 1] -= sign
        rhs[u, v, 0] -= sign
        rhs[u, v+1, 0] += sign
    assert clean(lhs) == clean(rhs)
    return sign, J

def compose(word, maps):
    """Direct right-to-left composition, independently of the monomial formula."""
    s, t = F(1), F(0)
    for x in reversed(word):
        b, c = maps[x]
        s, t = b*s, b*t+c
    return s, t

parity = ((F(2), F(0)), (F(2,3), F(-1,3)))
signs = ((F(64,81), F(1,81)), (F(64,81), F(-1,81)))
ternary = ((F(3,2), F(1)), (F(3,4), F(1)))

def short():
    words = 0
    hits = Counter()
    for n in range(3, 15):
        for w in product((0, 1), repeat=n):
            if not balanced(w):
                continue
            words += 1
            K = pref(w)
            for b in range(1, n-1):
                r = formal(w, K, b)
                if r:
                    sign, J = r
                    hits[sign] += 1
                    hits["multiple"] += len(J) > 1
    assert hits[-1] and hits[1] and hits["multiple"]
    print("Balanced words, lengths 3..14:", words)
    print("Formal coefficient identities, + and -:", hits[1], hits[-1],
          "including multiple swaps:", hits["multiple"])

def longer():
    # Exact lower and upper mechanical sequences at sqrt(2)-1.
    lengths = (2, 5, 12, 29, 70, 169, 408)
    count = 0
    directions = set()
    for offset in (0, 1, 17, 200):
        for upper in (0, 1):
            def value(i):
                t = i + offset
                return isqrt(2*t*t)-t+upper*int(t != 0)
            w = tuple(value(i+1)-value(i) for i in range(1750))
            K = pref(w)
            for b in lengths:
                a = (isqrt(8*b*b)+1)//2-b
                start = int(K[b] != a)
                end = len(w)
                while K[end]-K[end-b] != a:
                    end -= 1
                word = w[start:end]
                k = pref(word)
                direction, J = formal(word, k, b)
                directions.add(direction)
                for maps in (parity, signs, ternary,
                             ((F(2,5), F(0)), (F(2,5), F(1))),
                             ((F(1,2), F(3)), (F(4), F(-1))),
                             ((F(1), F(7)), (F(2), F(-5))),
                             ((F(2), F(-5)), (F(4), F(-15)))):
                    (b0,c0),(b1,c1) = maps
                    D = (1-b0)*c1-(1-b1)*c0
                    Q, Pb = compose(word[:b], maps)
                    _, P = compose(word, maps)
                    _, PL = compose(word[:-b], maps)
                    tail = sum(b0**(j-1-k[j-1])*b1**k[j-1] for j in J)
                    assert P-Pb-Q*PL == direction*D*Q*tail
                    if D == 0:
                        assert P == (1-compose(word, maps)[0])*5
                    count += 1
    assert directions == {1,-1}
    print("Long exact affine checks, including common fixed point:", count)

def examples():
    for n in (1, 2, 5, 10, 79, 200, 1024):
        K = [(3**i).bit_length()-1-i for i in range(n+2)]
        word = tuple(y-x for x,y in zip(K,K[1:]))
        assert (compose(word, ternary)[1]-1)/3 == sum(
            F(3**(j-1), 2**(K[j]+j)) for j in range(1,n+1))
        assert compose(word, parity)[1] == -sum(
            F(2**i, 3**K[i+1]) for i,x in enumerate(word) if x)
    print("Ternary and parity normalizations:", 14)

def blocks():
    words = [w for n in range(1, 6) for w in product((0, 1), repeat=n)]
    hits = Counter()
    for maps in (parity, signs):
        blockmap = {w: compose(w, maps) for w in words}
        for U, V in product(words, repeat=2):
            b0,c0 = blockmap[U]
            b1,c1 = blockmap[V]
            d = (1-b0)*c1-(1-b1)*c0
            assert (d == 0) == (U+V == V+U)
            assert d == compose(V+U,maps)[1]-compose(U+V,maps)[1]
            hits[d == 0] += 1
    print("Ordered block-map checks, commuting and noncommuting:", hits[True], hits[False])
    count = 0
    for n in range(1, 11):
        for w in product((0, 1), repeat=n):
            B,C = compose(w,signs)
            num = -sum(64**j * 81**(n-1-j) * (2*x-1) for j,x in enumerate(w))
            fixed = F(num,81**n-64**n)
            assert fixed == C/(1-B) and num%2 and 0 < abs(fixed) <= F(1,17)
            count += 1
    print("Periodic sign tails, lengths 1..10:", count)

if __name__ == "__main__":
    short()
    longer()
    examples()
    blocks()
    print("All finite identities passed. These checks do not prove a limit theorem.")
