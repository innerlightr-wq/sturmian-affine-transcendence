"""Finite checks of the residue expansion and the isolation of an active slot.

Run with Python 3.9+ and assertions enabled. All arithmetic is integral.
The series checks take theta = log(2)/log(3) and D = z d/dz.
"""
from math import comb, gcd, lcm

MODULI = (1, 2, 3, 4, 6)
DEGREE = 8192
ORDER = 4
RAYS = ((1,), (1, 2, 3, 4, 6, 8, 12), (2, 3, 5, 6, 10, 15, 30),
        (4, 6, 9, 12, 18, 36))


def sign(q, p):
    """Sign of q theta - p, with q positive and p nonnegative."""
    a, b = 1 << q, 3**p
    assert a != b
    return 1 if a > b else -1


def floor_table():
    """Maintain 3**h <= 2**j < 3**(h+1) by successive multiplication."""
    table = []
    h, power = 0, 1
    for j in range(DEGREE + 1):
        if 3*power <= 1 << j:
            h += 1
            power *= 3
        assert power <= 1 << j < 3*power
        table.append(h)
    return table


def rows():
    # The first two convergents are 0/1 and 1/1 since 1/2 < theta < 1.
    assert sign(2, 1) == 1 and sign(1, 1) == -1
    pp, m, p, n = 0, 1, 1, 1
    for _ in range(8):
        sigma = sign(n, p)
        assert abs(n*pp - m*p) == 1 and sign(m, pp) == -sigma
        # (m + x n) theta - (pp + x p) = (x - lambda)(n theta - p).
        a = 0
        while sign(m+(a+1)*n, pp+(a+1)*p) == -sigma:
            a += 1
        assert a >= 1
        N = a*n + m
        yield pp, m, p, n, sigma, a, N
        pp, m, p, n = p, n, a*p+pp, N


def crossings(pp, m, p, n, sigma, a, N):
    """Return j_b up to the last possible shifted contribution."""
    b, x = 0, 0
    while True:
        # floor(b lambda) increases by either a or a+1. Certify both bounds.
        b += 1
        x += a
        if sign(b*m+(x+1)*n, b*pp+(x+1)*p) == -sigma:
            x += 1
        j = b*m+x*n
        assert sign(j, b*pp+x*p) == -sigma
        assert sign(j+n, b*pp+(x+1)*p) == sigma
        assert j == b*N+n*(x-b*a) and 0 <= x-b*a < b
        if j+n > DEGREE:
            break
        yield j


def series_checks(data):
    floors = floor_table()
    powers = [[j**r for j in range(DEGREE+1)] for r in range(ORDER+1)]
    tests = noncoprime = 0
    print(f"theta = log(2)/log(3), degrees 0..{DEGREE}, Euler orders 0..{ORDER}")
    print(f"Every residue s for e in {MODULI}")
    print("Previous  Current   sigma    a     N   #b with j_b+n <= cutoff")
    for pp, m, p, n, sigma, a, N in data:
        sites = list(crossings(pp, m, p, n, sigma, a, N))
        assert sites[0] == N
        print(f"{pp}/{m}".ljust(10) + f"{p}/{n}".ljust(10)
              + f"{sigma:+5} {a:4} {N:5} {len(sites):9}")
        # P(z) before multiplication by 1 + z^n + ... + z^((e-1)n).
        base = floors[:n] + [p]*(DEGREE+1-n)
        base[n] -= int(sigma < 0)
        for e in MODULI:
            L = e*n
            noncoprime += int(gcd(n, e) > 1)
            model, tail = [0]*(DEGREE+1), [0]*(DEGREE+1)
            for h in range(e):
                for j in range(h*n, DEGREE+1):
                    model[j] += base[j-h*n]
            for site in sites:
                for t in range(1, e+1):
                    j = site+n*t
                    if j <= DEGREE:
                        tail[j] += sigma

            for s in range(e):
                # Form G directly from floor values, project the RHS only
                # after multiplying P and summing all e shifted crossings.
                g = [h if j % e == s else 0 for j, h in enumerate(floors)]
                rhs = [0]*(DEGREE+1)
                for j in range(s, DEGREE+1, e):
                    rhs[j] = model[j] + tail[j]
                for r in range(ORDER+1):
                    # D^r(z^L G) = z^L sum_h binom(r,h) L^(r-h) D^h G.
                    weights = [comb(r, h)*L**(r-h) for h in range(r+1)]
                    for j in range(DEGREE+1):
                        left = powers[r][j]*g[j]
                        if j >= L and g[j-L]:
                            left -= sum(w*powers[h][j-L] for h, w in
                                        enumerate(weights))*g[j-L]
                        right = powers[r][j]*rhs[j]
                        assert left == right, (p, n, e, s, r, j, left, right)
                    tests += DEGREE+1
    print(f"{noncoprime} of {len(data)*len(MODULI)} pairs (n,e) have gcd(n,e)>1")
    print(f"{tests} coefficient comparisons passed, including projected zeros")
    # At this negative-sign convergent, dropping e_0 gives p=2 at z^3.
    assert floors[3] == 1 and sign(3, 2) == -1
    print("Omitting e_0 fails at p/n=2/3, e=6, s=3, degree 3 (2 instead of 1)")


def lift(n, N, M, u, v, target, w):
    """Inverse of [[n,N],[-v,u]] modulo M, with 1 <= J <= M < P <= 2M."""
    P = M + 1 + (u*target-N*w-1) % M
    J = 1 + (v*target+n*w-1) % M
    assert 1 <= J <= M < P <= 2*M
    assert (n*P+N*J-target) % M == (-v*P+u*J-w) % M == 0
    return P, J


def eligible(n, N, e, active, P, J):
    """Test all residue slots on the active multiplicities of one ray."""
    return [(d, t) for d in active if P % d == J % d == 0
            for t in range(e) if (n*(P//d)+N*(J//d)) % e == t]


def isolation_checks(data):
    pairs = {(n, N) for N in range(2, 49) for n in range(1, N) if gcd(n, N) == 1}
    pairs.update((row[3], row[6]) for row in data)
    tests = 0
    for n, N in sorted(pairs):
        u = pow(n, -1, N)
        v = (1-n*u)//N
        assert n*u+N*v == 1
        for e in MODULI:
            for ks in RAYS:
                M = e*lcm(*ks)
                for i, k in enumerate(ks):
                    # Smaller multiplicities are inactive. Testing every
                    # residue on all remaining multiplicities covers subsets.
                    for s in range(e):
                        P, J = lift(n, N, M, u, v, k*s, k)
                        assert eligible(n, N, e, ks[i:], P, J) == [(k, s)], (
                            n, N, e, ks, k, s, P, J)
                        tests += 1
    print("\nIsolation with U=nP+NJ, W=-vP+uJ, nu+Nv=1")
    print(f"{len(pairs)} coprime pairs, all 1 <= n < N <= 48 plus the rows above")
    print("Multiplicities per ray", RAYS)
    print(f"{tests} lifts passed for every minimum k and every s modulo e")
    # Dropping the W constraint permits a larger multiplicity to intrude.
    n, N, e, ks = 8, 19, 4, (2, 4)
    u, v, M = 12, -5, e*lcm(*ks)
    bad = lift(n, N, M, u, v, 0, 0)
    good = lift(n, N, M, u, v, 0, 2)
    assert eligible(n, N, e, ks, *bad) == [(2, 0), (4, 0)]
    assert eligible(n, N, e, ks, *good) == [(2, 0)]
    print("Example n=8, N=19, e=4, M=16, U=0 modulo M")
    print(f"W=0 modulo M gives (P,J)={bad}, admitting (2,0) and (4,0)")
    print(f"W=2 modulo M gives (P,J)={good}, admitting only (2,0)")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    data = list(rows())
    series_checks(data)
    isolation_checks(data)
    print("\nAll finite checks passed. They do not establish the infinite result.")
