# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Elias De Jesús
"""Exact finite tests for the FLP proof draft. Run with Python 3.9+ and assertions enabled."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter

def pref(w):
    t=[0]
    for i in w:
        t.append(t[-1]+i)
    return t

def runs(mask):
    i=0
    while i<len(mask):
        if mask[i]:
            j=i+1
            while j<len(mask) and mask[j]:
                j+=1
            yield i,j
            i=j
        else:
            i+=1

def inspect_factors(w,good,H):
    """Balance and a short shift over the union of all retained subwords."""
    P=pref(w)
    parts=list(runs(good))
    lower,upper=None,None
    for d in range(1,2*H+1):
        A=[P[i+d]-P[i] for a,b in parts for i in range(a,b-d)]
        if not A: continue
        assert max(A)-min(A)<=1
        lo,hi=F(max(A)-1,d),F(min(A)+1,d)
        lower=lo if lower is None else max(lower,lo)
        upper=hi if upper is None else min(upper,hi)
    if lower is None: return 1,0,[],1
    assert lower<upper
    # Rational proxy interior to every interval, with no short ties.
    h=2
    while True:
        slope=lower+(upper-lower)/h
        if slope.denominator>2*H: break
        h+=1
    b=min(range(1,H+1),key=lambda i:abs(i*slope-round(i*slope)))
    a=round(b*slope)
    sign=1 if b*slope>a else -1
    exc=[]
    for x,y in parts:
        E=[P[i+b]-P[i]-a for i in range(x,y-b)]
        assert set(E)<={0,sign}
        J=[x+i for i,k in enumerate(E) if k]
        assert all(j-i>H for i,j in zip(J,J[1:]))
        exc+=J
    return b,a,exc,sign

def balanced(w):
    t=pref(w)
    for b in range(1,len(t)):
        f=[y-x for x,y in zip(t,t[b:])]
        if max(f)-min(f)>1: return False
    return True

def check_series(w,b,a,ell,z):
    # Auxiliary coefficient identity for the fixed multiplier, with both finite boundary terms kept.
    n=len(w)-b
    P=pref(w)
    E=[P[i+b]-P[i]-a for i in range(n+1)]
    poly=sum((w[i+b]-w[i])*z**i for i in range(n))
    rhs=-E[0]+(1-z)*sum(E[i]*z**(i-1) for i in range(1,n))+E[n]*z**(n-1)
    assert poly==rhs
    j=next((i for i in range(1,n) if E[i]),None)
    if j is not None:
        u=(poly+E[0]-E[n]*z**(n-1))/z**(j-1)
        assert u.numerator%ell and u.denominator%ell

def lift(p,q,X,N,s):
    pts=[X*F(p,q)**i for i in range(N+1)]
    zs=[(x-s)//1 for x in pts]
    rs=[p*(x-s-z) for x,z in zip(pts,zs)]
    ms=[q*y-p*x for x,y in zip(zs,zs[1:])]
    assert all(0<=r<p for r in rs)
    assert all(m==(p-q)*s+rs[i]-F(q,p)*rs[i+1] for i,m in enumerate(ms))
    return zs,rs,ms

def check_holes(p,q,X,N,s,H,removed,tau):
    z,r,m=lift(p,q,X,N,s)
    lam=F(q,p)
    good=[i not in removed and y<=1+tau for i,y in enumerate(r)]
    assert tau<lam**(2*H-1)*(1-lam*(1+tau))
    b,a,exc,sign=inspect_factors(m,good,H)
    J=sum(1 for _ in runs([not k for k in good]))
    D=len(good)-sum(good)
    t=H; M=N-t-b
    d=[z[t+i+b]-z[t+i] for i in range(M+1)]
    e=[m[t+i+b]-m[t+i] for i in range(M)]
    cover=[not all(good[t+i:t+i+b+2]) or t+i in exc or t+i+1 in exc for i in range(M)]
    assert all(in_cover or not err for in_cover,err in zip(cover,e))
    assert sum(cover)<=D+J*(b+1)+2*len(exc)
    total=p*d[0]
    for u,v in runs(cover):
        blk=sum(e[i]*lam**i for i in range(u,v))
        total+=blk
        scaled=blk/lam**u
        assert (p**(v-u-1))%scaled.denominator==0
        assert abs(scaled)<=2*max(map(abs,m))/(1-lam)
    assert total==p*lam**M*d[-1]
    return D,J

def periodic(p,q,w,N):
    """Exact realization of periodic balanced digits through time N."""
    lam=F(q,p)
    L=len(w)
    y=[sum(w[(i+j)%L]*lam**j for j in range(L))/p/(1-lam**L) for i in range(L)]
    assert max(y)-min(y)<=F(1,p)
    modulus=q**N
    # Solve backwards by the inverse of p modulo q^N.
    inv=pow(p,-1,modulus)
    z0=0
    for i in reversed(range(N)):
        z0=(q*z0-w[i%L])*inv%modulus
    z0=z0 or modulus
    X=F(z0)+y[0]
    s=min(y)
    zs,r,m=lift(p,q,X,N,s)
    assert z0==zs[0] and m==[w[i%L] for i in range(N)]
    assert all(v==p*(y[i%L]-s) for i,v in enumerate(r))
    return z0,X,s

def main():
    words=checks=0
    for n in range(2,14):
        for w in product([0,1],repeat=n):
            if not balanced(w): continue
            words+=1
            for H in sorted({1,max(1,n//4),n//2}):
                b,a,exc,sign=inspect_factors(w,[True]*(n+1),H)
                for ell,z in [(2,F(2,5)),(3,F(-12,5))]:
                    check_series(w,b,a,ell,z)
                    checks+=1
    print("Balanced words at lengths 2..13",words,"finite sparse identities",checks)
    print("p/q=5/2, repeated 00101. Columns are N, least positive z0, bit length")
    w=[0,0,1,0,1]
    for N in (8,16,32,64,128,256):
        z,X,s=periodic(5,2,w,N)
        if N==16:
            arc=[(X*F(5,2)**i)%1 for i in range(18)]
            assert X==F(6619136,3093) and z==2140 and s==F(116,3093)
            assert set(arc[:-1])=={F(i,3093) for i in (116,290,725,266,665)}
            assert all(s<=y<=s+F(1,5) for y in arc[:-1])
            assert arc[-1]==F(4543,6186)>s+F(1,5)
        print(N,z,z.bit_length())
    count=0
    for p,q in [(3,2),(5,2),(7,3),(10,3),(13,3),(81,64)]:
        assert gcd(p,q)==1
        N=54
        for v,l in [(1,3),(2,5),(5,8),(8,13)]:
            w=[(i+1)*v//l-i*v//l for i in range(l)]
            _,X,s=periodic(p,q,w,N)
            for H in (1,3,7,11):
                lam=F(q,p)
                tau=(1-lam)*lam**(2*H)/4
                for gaps in ([],[0],[13,27,49],range(12,21),[0,1,6,7,8,N],range(0,N+1,2)):
                    for sign in [1,-1]:
                        # For negative multipliers, reflect the whole arc.
                        s1=s if sign>0 else (-s-F(1,p))%1
                        D,J=check_holes(p,q,sign*X,N,s1,H,set(gaps),tau)
                        assert D==len(gaps)
                        count+=1
                # Perturb the multiplier, retaining all points with a small excess.
                D,J=check_holes(p,q,X+tau*lam**N/p,N,s,H,[],tau)
                assert D==0
                count+=1
    print("Tests of clipped windows, signed multipliers and widened arcs",count)
    # Include exact samples meeting both endpoints, and arcs wrapping around zero.
    hits=Counter()
    for p,q in [(3,2),(5,2),(7,3),(10,3)]:
        for u in range(-50,51):
            if not u: continue
            X=F(u,p*(p-q))
            for n in (1,2,3,5):
                for s in {X*F(p,q)**i%1 for i in range(n+1)}:
                    _,r,m=lift(p,q,X,n,s)
                    if max(r)<=1:
                        assert balanced(m)
                        hits["arcs"]+=1
                        hits["both_endpoints"]+=int(min(r)==0 and max(r)==1)
                        hits["wrapping"]+=int(s+F(1,p)>1)
    assert all(x>0 for x in hits.values())
    print(dict(hits))
    print("All finite checks passed. No asymptotic claim follows from the tests.")

if __name__=="__main__":
    main()
