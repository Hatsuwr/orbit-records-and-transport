"""Finite integer comparisons for the rational orbit and moving-cut formulas.

Run with python -I -B -S transfers.py. These checks do not prove the theorems.
"""
from collections import Counter
from math import gcd


def angles(max_h):
    for h in range(3, max_h + 1):
        for a in range(1, (h + 1) // 2):
            if gcd(a, h) == 1:
                yield a, h


def records(a, h):
    r = h
    for q in range(1, h):
        if q * a % h < r:
            r = q * a % h
            yield q, r


def orbit(a, h, q, z=0):
    w = [0] * h
    for j in range(q):
        w[(z + a * j) % h] += 1
    return w


def shifted(w, b):
    return [x - b[i] + b[(i + 1) % len(w)] for i, x in enumerate(w)]


def transfers(w, v):
    # Moving a cut by at most one mesh shifts mass to the left. For any
    # empty initial cell the constraints determine all transfers uniquely.
    h = len(w)
    j = w.index(0)
    b = [0] * h
    for d in range(h - 1):
        i = (j + d) % h
        b[(i + 1) % h] = b[i] + v[i] - w[i]
    if any(t < 0 or t > w[i] for i, t in enumerate(b)):
        return None
    assert shifted(w, b) == v
    return b


def check_arithmetic(counts):
    for a, h in angles(149):
        counts["angles"] += 1
        p, v = (0, h), (1, a)
        for q, r in records(a, h):
            counts["positive records"] += 1
            assert v == (q, r)
            b = (p[1] + r - 1) // r
            p, v = v, (b * q - p[0], b * r - p[1])
            heights = []
            z = 0
            for mass in orbit(a, h, q):
                heights.append(z)
                z += h * mass - q
            assert z == 0
            center = sorted(heights)[h // 2]
            y = sum(abs(z - center) for z in heights)
            g = gcd(q, r)
            assert g == gcd(q, h)
            counts["nontrivial gcd"] += int(g > 1)
            F = q * r - q - r
            counts["clipped records"] += int(F > h)
            kappa = 1 + 2 * g**2 if (F + h) // g % 2 == 0 else 1 - g**2
            S = sum(F - h - 2 * (q * x + r * u)
                    for x in range(r)
                    for u in range(max(0, (F - h - 2 * q * x + 2 * r - 1) // (2 * r))))
            assert 12 * y == 3 * h**2 + (q**2 - 1) * (r**2 - 1) - kappa - 24 * S
            if h == 2 * a + 1:
                counts["near-half records"] += 1
                rem = r * ((q + 1) // 2) % q
                assert 8 * q * y == (h * q**2 * (h - q) + h**2 + h * q
                                     - 2 * q**2 + 16 * rem * (q - rem))
            # Compare f(X) to Y/h^2 after clearing the denominator 12*h^2*q*r.
            R = q * r
            num = (3 * h**2 + R**2) * R if R <= h else 3 * R**2 * h + h**3
            assert 0 <= num - 12 * y * R <= 12 * h * (q + r)**2
        assert v == (h, 0)


def check_suffixes(counts):
    for a, h in angles(67):
        for q, r in records(a, h):
            w = orbit(a, h, q)
            for z in range(h):
                counts["ordinary translations"] += 1
                b = transfers(w, orbit(a, h, q, z))
                if b is None:
                    continue
                counts["ordinary feasible"] += 1
                s = sum(b)
                assert s in (0, q) or r == 1
                assert b == orbit(a, h, s, (q - s) * a)


def check_pairs(counts):
    for k in range(3, 22, 2):
        l = k + 2
        h = k * l
        a = (h - 1) // 2
        for alpha, beta in ((1, 1), (1, 2), (2, 1), (3, 7)):
            def state(z, right):
                return [alpha * x + beta * y for x, y in
                        zip(orbit(a, h, k, z - right), orbit(a, h, l, z))]
            for old in (0, 1):
                w = state(0, old)
                for z in range(h):
                    for new in (0, 1):
                        counts["mixed translations"] += 1
                        b = transfers(w, state(z, new))
                        allowed = (z in (0, h - 1) if old == new
                                   else z == (h - 1 if old else 0))
                        assert (b is not None) == allowed
                        if not allowed:
                            continue
                        counts["mixed feasible"] += 1
                        if old == new:
                            assert b == (w if z else [0] * h)
                        elif old:
                            assert b == [beta * x for x in orbit(a, h, l)]
                        else:
                            assert b == [alpha * x for x in orbit(a, h, k)]


def check_initial(counts):
    for a, h in angles(75):
        q = pow(a, -1, h)
        p = -2
        w = orbit(a, h, q, p * a)
        for b in range(1, h):
            counts["initial transitions"] += 1
            counts["initial b>q"] += int(b > q)
            c = orbit(a, h, b, (p + q - b) * a)
            assert min(c) == 0
            assert shifted(w, c) == orbit(a, h, q, (p - b) * a)
        for m in range(4):
            counts["circuit multiplicities"] += 1
            Q = q + m * h
            for b in (0, Q // 2, Q):
                c = orbit(a, h, b, (Q - b) * a)
                v = shifted(orbit(a, h, Q), c)
                assert v == [m + x for x in orbit(a, h, q, -b * a)]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    counters = Counter()
    check_arithmetic(counters)
    check_suffixes(counters)
    check_pairs(counters)
    check_initial(counters)
    for label, value in counters.items():
        print(f"{label} = {value}")
