# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Elias De Jesús
"""Exact examples for the two explanatory deductions added to the preprint.
Standard library only. Run without -O. No claim about limits follows."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

# A map is (slope, constant term). Compose as left(right(X)).
def comp(left, right):
    a, b = left
    c, d = right
    return (a*c, b+a*d)

def transform(word, maps):
    f = (F(1), F(0))
    for symbol in word:
        f = comp(f, maps[symbol])
    return f

def codes():
    H = (F(4), F(-69,17))
    parity = {'0':(F(2), F(0)), '1':(F(2,3), F(-1,3))}
    signs = {j:(F(64,81), F(-j,81)) for j in (-1,1)}
    code = {-1:'111100', 1:'111010'}
    words = 0
    for n in range(1,10):
        images = set()
        for w in product((-1,1), repeat=n):
            image = ''.join(code[x] for x in w)
            assert image not in images
            images.add(image)
            left = comp(H,transform(w,signs))
            right = comp(transform(image,parity),H)
            assert left == right
            words += 1
    print('Conjugacy, both coefficients, all sign strings of lengths 1..9:', words)

def repetitions():
    tests = 0
    nonzero = 0
    for p,q in ((3,2),(5,2),(7,3),(11,2),(17,3),(35,6)):
        assert gcd(p,q)==1
        for xi,s in product((F(-11,9),F(3,7),F(2**9),F(-1,17)),
                            (F(0),F(13,14),F(1,5))):
            z=[(xi*F(p,q)**i-s)//1 for i in range(86)]
            m=[q*y-p*x for x,y in zip(z,z[1:])]
            for n in range(1,13):
                known={}
                for j in range(len(m)-n+1):
                    vector=tuple(m[j:j+n])
                    if vector in known:
                        i=known[vector]
                        assert q**n*(z[j+n]-z[i+n]) == p**n*(z[j]-z[i])
                        assert (z[j]-z[i]) % q**n == 0
                        if z[j] != z[i]:
                            assert abs(z[j]-z[i])>=q**n
                            nonzero+=1
                        tests += 1
                    known[vector]=j
    assert nonzero>0
    print('Repeated-factor congruences:',tests, 'with nonzero initial difference:',nonzero)

def truncated_pairs():
    # P_{b+L}-P_b-Q P_L when the final swap is only partly present.
    # E_0=0, E_L nonzero. Track the unpaired last position separately.
    counts=Counter()
    cases=(((F(2),F(7)),(F(3,2), F(-2))),
           ((F(1,2),F(1)),(F(4),F(1))))
    for n in range(3,10):
        for w in product((0,1),repeat=n):
            K=[0]
            for x in w:
                K.append(K[-1]+x)
            for b in range(1,n-1):
                L=n-b
                E=[K[i+b]-K[i]-K[b] for i in range(L+1)]
                sign=E[-1]
                if abs(sign)!=1 or set(E)!={0,sign}:
                    continue
                J=[i for i,e in enumerate(E) if e]
                if any(j-i<=b for i,j in zip(J,J[1:])):
                    continue
                for maps in cases:
                    (b0,c0),(b1,c1)=maps
                    delta=(1-b0)*c1-(1-b1)*c0
                    Q,Pb=transform(w[:b],maps)
                    lhs=transform(w,maps)[1]-Pb-Q*transform(w[:L],maps)[1]
                    def T(i):
                        return b0**(i-K[i])*b1**K[i]
                    end=Q*T(L-1)*sign*(c1-c0)
                    complete=Q*sign*delta*sum(T(j-1) for j in J if j<L)
                    assert lhs==end+complete
                    counts[sign]+=1
                    counts['mixed']+=len(J)>1
    assert counts[1] and counts[-1] and counts['mixed']
    print('Truncated swaps, positive and negative:',counts[1],counts[-1],
          'including complete pairs:',counts['mixed'])

if __name__=='__main__':
    codes()
    repetitions()
    truncated_pairs()
    print('Finite checks passed.')
