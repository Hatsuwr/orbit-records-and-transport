"""Check all exceptional formulas, matching signed forms, and supporting inequalities.
Example: python -I -B -S exception_check.py 99
Only the Python standard library is used.
"""
from math import isqrt
from sys import argv


def deviations(y):
    v = sorted(y)
    m = v[len(v) // 2]
    return sum(abs(u - m) for u in v)


def point(h, z):
    a = (h - 1) // 2
    S = {i * a % h for i in range(z)}
    d = []
    x = 0
    for t in range(h):
        d.append(x)
        x += h * (t in S) - z
    u = (h - z) // 2
    n = (z - 1) // 2
    y = deviations(d)
    b = u * (n + 1) % z
    assert y == 2 * sum(abs(u * (n + 1) - z * j)
                        for j in range(u + 1)) + u * n * (n - 1)
    assert 8*y*z == (h*z*(h-z) + h - 2*z)*z + h*h + 16*b*(z-b)
    return z, y, d


def check(h):
    points = [point(h, z) for z in range(1, h, 2)]
    k = isqrt(h + 1) - 1
    special = k >= 3 and k*(k+2) == h
    if special:
        for z, y, _ in points:
            margin = (h * (h - 2*k - 3) - 2) * z + h*h + h*(2*k + 3) - 8*y
            assert margin >= 0
            assert (margin == 0) == (z in (1, k, k+2))
    tested = 0
    seen = set()
    for j, (z, y, d) in enumerate(points):
        for r, w, e in points[j:]:
            if not all((q-z)*(w-y) >= (r-z)*(v-y) for q, v, _ in points):
                continue
            if r != z and (r*y < z*w or (h-z)*w < (h-r)*y):
                continue
            for t in range(1 if r == z else 0, h):
                tested += 1
                if deviations([x+v for x, v in zip(d, e[t:]+e[:t])]) == y+w:
                    seen.add((z, r, t))
    expected = {(k, k+2, 0), (k, k+2, h-1)} if special else set()
    assert seen == expected, (h, seen, expected)
    return len(points), tested, len(seen)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    H = int(argv[1]) if len(argv) == 2 else 99
    cases = [check(h) for h in range(3, H + 1, 2)]
    n, t, pairs = map(sum, zip(*cases))
    print(f"Odd h <= {H}, a=(h-1)/2. Verified {n} exact heights and "
          f"{t} rotated comparisons. All {pairs} compatible pairs as predicted.")

