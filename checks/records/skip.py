"""Independent grid and exact arithmetic checks for rational record envelopes."""
from fractions import Fraction as F
from math import gcd

def records(a, h):
    """Negative Euclidean algorithm on (index, least positive remainder)."""
    q0, r0, q, r = 0, h, 1, a
    while r:
        yield q, r
        c = (r0 + r - 1) // r
        q0, r0, q, r = q, r, c*q - q0, c*r - r0
    assert r0 == 1 and q == h

def direct(a, h, q):
    """Compute T_q=q h^2 d(sigma_q) by the sorted height definition."""
    support = {(a*i) % h for i in range(q)}
    assert len(support) == q
    heights = []
    u = 0
    for i in range(h):
        heights.append(u)
        u += h * (i in support) - q
    assert u == 0
    heights.sort()
    m = h // 2
    return sum(heights[-m:]) - sum(heights[:m])

def moments(n, a, b, m):
    """For y_i=floor((a*i+b)/m), return sum(y_i), sum(i*y_i), sum(y_i^2)."""
    if n == 0:
        return 0, 0, 0
    u, a = divmod(a, m)
    v, b = divmod(b, m)
    first, second = n*(n-1)//2, n*(n-1)*(2*n-1)//6
    k = (a*(n-1)+b)//m
    x, y, z = 0, 0, 0
    if k:
        t0, t1, t2 = moments(k, m, m - b + a - 1, a)
        x, y, z = n*k - t0, first*k - (t2 - t0)//2, n*k*k - t0 - 2*t1
    return (x + u*first + v*n,
            y + u*second + v*first,
            z + 2*u*y + 2*v*x + u*u*second + 2*u*v*first + v*v*n)

def fast(h, q, r):
    """Laurent identity and weighted floor sums; handles gcd(h,q)>1."""
    twice_c = h - q - r*(q-1)
    def side(A):
        n = min(q, max(0, (A+2*r-1)//(2*r)))
        m0, m1, m2 = moments(n, -2*r, A + 2*q - 1, 2*q)
        return (A+q)*m0 - 2*r*m1 - q*m2
    return side(2*h-2*q-twice_c) - side(-2*q-twice_c)

def check(a, h):
    out, r = [], h
    for q in range(1, h):
        x = a*q % h
        if x < r:
            out.append((q, x))
            r = x
    assert list(records(a, h)) == out
    noncoprime = 0
    for q, r in out:
        noncoprime += int(gcd(q, h)>1)
        t = direct(a, h, q)
        assert t == fast(h, q, r), (a, h, q, r, t)
        x = F(q*r, h)
        f = (3+x*x)/12 if x <= 1 else x/4+1/(12*x)
        assert 0 <= f - F(t, h*h) <= F((q+r)**2, h*h)/x
    return len(out), noncoprime

def first_contact(s, a):
    h = a*s + 1
    t0 = h*h // 4
    best, at = -t0, a
    for j in range(1, a):
        val = fast(h, s*j+1, a-j) - t0
        if val * at > best * j or (val * at == best * j and j < at):
            best, at = val, j
    return at

def row_check(s, a, j, k, n):
    h = s*a + 1
    q, Q, N = s*j+1, s*k+1, n*(n-1)//2
    target = F(a-j, q*h)
    gamma = F(a, h)
    V = (1 - gamma + target)/N
    cnt, rem = divmod(N*(k-j), k*(q-j))
    assert rem == 0 and 0 < cnt < N
    w = V*Q/(Q-k)
    assert cnt*V + (N-cnt)*w == 1
    assert cnt*V*gamma + (N-cnt)*w*F(a-k, Q*h) == target
    assert (cnt*V*direct(a,h,1) + (N-cnt)*w*F(direct(a,h,Q), Q)
            > F(direct(a,h,q), q))
    return cnt, V, w

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    cases = contacts = noncoprime = 0
    for h in range(3, 161):
        for a in range(1, (h+1)//2):
            if gcd(a,h) != 1:
                continue
            nr, ng = check(a,h)
            cases += 1
            contacts += nr
            noncoprime += ng
    print("Grid and arithmetic checks:", cases, "angles,", contacts,
          "records, including", noncoprime, "with gcd(q,h)>1.")
    assert [direct(6,37,q) for q in (1,7,13)] == [342,438,552]
    assert row_check(6,6,1,2,9)==(3,F(1,42),F(13,462))
    finite = 0
    for s in (6,7,8,9,10):
        for a in range(5,101):
            k = first_contact(s,a)
            for j in range(1,k):
                row_check(s,a,j,k,2*k*(s*j+1-j))
                finite += 1
    print("Finite realizability checks:", finite)
    for s in (6,9,12):
        result = [(a,first_contact(s,a)) for a in (100,400,1600,6400,25600)]
        print("a, J for s =",s, result)
    print("All checks passed.")
