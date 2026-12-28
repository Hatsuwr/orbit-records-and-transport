"""Integer witnesses and the two upper estimates for phase stability.

These finite tests complement the proof. They do not infer sharpness from
finite samples. Distances on a grid are computed by a median of prefix sums.
"""
from collections import Counter
from fractions import Fraction
from math import gcd


if not __debug__:
    raise RuntimeError("Enable Python assertions")


def heights(h, a, q):
    """Construct heights in units 1/(h Q), at excess r_q/q."""
    g = gcd(h, q)
    d, Q = h//g, q//g
    p, f = divmod(Q*a, d)
    assert f
    x = [(Q*i) % d for i in range(h)]
    if 2*f <= d:
        return 'forward', [-i for i in x]
    p, f = p+1, d-f
    if d % 2 == 0:
        return 'even', [min(i, d-i) for i in x]
    if Q == f == 1:
        assert g >= 2
        b = [int(j < g//2) for j in range(g)]
        H = []
        for j in range(g):
            H.extend(i+b[(j+p*i) % g] if 2*i < d else d-i+b[(j+1) % g]
                     for i in range(d))
        return 'offsets', H
    B, sign = (Q, 1) if Q >= 2 else (f, -1)
    j, s = divmod(d, 2*B)
    y = [0]*d
    for i in range(j):
        y[i*B] = 2*B
    y[j*B] = s
    H = [0]
    for v in y:
        H.append(H[-1]+1-v)
    assert H[-1] == 0
    assert sorted(H[1:j*B+1]) == list(range(1-(j+1)*B, 1-B))
    assert H[j*B+1:] == list(range(1-j*B-s, 1))
    label = 'long step' if sign == 1 else 'reflected'
    return label, [H[(sign*i) % d] for i in x]


def check_row(h, a, q):
    """Directly check weights, all block constraints, and the grid cost."""
    label, H = heights(h, a, q)
    Q = q//gcd(q, h)
    r = min(a*q % h, -a*q % h)  # equals h times the distance to Z
    weights = [Q+H[(i+1) % h]-H[i] for i in range(h)]
    assert min(weights) >= 0 and sum(weights) == h*Q
    sums = [0]
    for w in weights*2:
        sums.append(sums[-1]+w)
    assert min(sums[i+a]-sums[i] for i in range(h))*q >= (q*a-r)*Q
    u = [sums[i]-i*Q for i in range(h)]
    m = sorted(u)[h//2]
    assert 8*q*sum(abs(z-m) for z in u) >= h*h*Q
    return label


def check_upper(h, a, q):
    """Check every strict denominator record with positive residual."""
    p, rem = divmod(q*a, h)
    sign = 1
    if 2*rem > h:
        sign, p, rem = -1, p+1, h-rem
    assert rem and q*rem < h and gcd(p, q) == 1
    Q = next(k for k in range(1, q) if (k*p+sign) % q == 0)
    P = (Q*p+sign)//q
    R = abs(Q*a-P*h)
    assert gcd(Q, P) == 1 and rem < R <= h//q and Q*rem+q*R == h
    x = Fraction(Q, q)
    z = Fraction(q*rem, h)
    assert min(2-x*z+z*z/3, 2-x*z+x*x/3) <= 2
    return 'orbit' if z <= x else 'smoothing'


if __name__ == '__main__':
    lower, upper = Counter(), Counter()
    for h in range(3, 65):
        for a in range(1, (h+1)//2):
            if gcd(h, a) != 1:
                continue
            best = a
            for q in range(1, h):
                lower[check_row(h, a, q)] += 1
                r = min(q*a % h, -q*a % h)
                if r < best:
                    upper[check_upper(h, a, q)] += 1
                    best = r
    assert len(lower) == 5 and len(upper) == 2
    print('Rational heights, all denominators through 64:', sum(lower.values()))
    for key, hits in sorted(lower.items()):
        print(key, hits)
    print('Strict records after the first:', sum(upper.values()))
    for key, hits in sorted(upper.items()):
        print(key, hits)
