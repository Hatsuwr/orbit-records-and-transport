"""Exact checks for phase stability, including the family h = a*q - 1.

Use Python 3.12+ with assertions enabled. The 2/5 example tests the abstract
grid program. The 2/13 example is attainable with three and six pairs.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement

if not __debug__:
    raise RuntimeError("Enable assertions.")


def score(w):
    """Circular median cost of one possibly unnormalized row."""
    h, mass = len(w), sum(w)
    u = [Q(0)]
    for x in w[:-1]:
        u.append(u[-1] + x - mass / h)
    u.sort()
    k = h // 2
    return (sum(u[-k:]) - sum(u[:k])) / h


def cuts(a, q, h):
    """Check both averaging bounds and the obstruction to interior contact."""
    m, bound = h//2, (h//2)*(h*h//4)
    # In odd order rotate the omitted point to h-1.
    count = 0
    for A in combinations(range(2*m), m):
        count += 1
        B = set(range(2*m)).difference(A)
        costs = [sum(c*(j-i) % h for i in A for j in B) for c in (1, q)]
        assert max(costs) <= bound
        if min(costs) < bound:
            continue
        assert h % 2 == 0
        # A separable matrix u_i - u_j has zero rectangle differences.
        # Two A-to-B transitions in either order give a negative rectangle
        # for every strictly positive combination of the two costs.
        for step, multiplier in ((1, 1), (a, q)):
            edges = [(i, (i+step) % h) for i in A if (i+step) % h in B]
            if len(edges) >= 2:
                (i, j), (k, l) = edges[:2]

                def rectangle(c):
                    return (c*(j-i) % h + c*(l-k) % h
                            - c*(l-i) % h - c*(j-k) % h)

                assert rectangle(multiplier) == -h
                assert rectangle(1) <= 0 and rectangle(q) <= 0
                break
        else:
            raise AssertionError("Consecutive in both orders")
    return count


def family():
    """Test every a,q in the specified family up to denominator 95."""
    pairs = positions = masks = 0
    for a in range(2, 33):
        for q in range(3, 96//a + 1):
            h = a*q - 1
            pairs += 1
            for i in range(h):
                y, x = divmod(i, a)
                assert q*i % h == q*x + y
                # Clear denominators at excess e/(qh). Both sides are affine.
                for e in (1, 2, h+1):
                    assert (q*h*x + e*h*y ==
                            q*(e-1)*i + (h+1-e)*(q*i % h))
                positions += 1
            gamma, peak = Q(a, h), Q(h*h//4, h*h)
            w = tuple(Q(int(i % a == 0), q) for i in range(h))
            assert sum(w) == 1
            assert min(sum((w+w)[i:i+a]) for i in range(h)) == Q(1, q)
            assert score(w) == peak/q
            assert score((Q(1),) + (Q(0),)*(h-1)) == peak
            # c orbit rows and n-c point rows, including both endpoints.
            for n in (3, 6, 10):
                for c in range(n+1):
                    v = 1/(n+Q(c, q-1))
                    delta = n*v - (1-gamma)
                    assert Q(1, q*h) <= delta <= gamma
                    assert n*(q-1)*(gamma-delta)/(1-gamma+delta) == c
                    assert (v*(n-c)*peak + c*v*q/(q-1)*(peak/q) ==
                            peak*(1-(q-1)*(gamma-delta)))
            if h <= 15:
                masks += cuts(a, q, h)
    print('h = a*q - 1:', pairs, 'parameters,', positions,
          'residues,', masks, 'ordered cuts through h = 15')


def rows(h):
    """Normalized vertices, indexed by the minimum two-cell mass t."""
    yield Q(2, h), (Q(1, h),) * h
    for i in range(h):
        yield Q(0), tuple(Q(j == i) for j in range(h))
    # At t>0 divide by t to obtain a vertex of the fractional cover
    # polyhedron. Besides all halves there are minimal binary covers.
    # Zero positions are independent and every one neighbors a zero.
    for m in range((h + 2) // 3, h // 2 + 1):
        for zeros in combinations(range(h), m):
            s = ''.join('0' if i in zeros else '1' for i in range(h))
            if '00' not in s*2 and '111' not in s*2:
                yield Q(1, h-m), tuple(Q(int(c), h-m) for c in s)


def mix(p, q, x):
    """Point at abscissa x on the segment joining p and q."""
    (a, u), (b, v) = p, q
    t = (x-a) / (b-a)
    return tuple(i + t*(j-i) for i, j in zip(u, v))


def envelope():
    """Check the middle line and its contacts on small odd cycles."""
    count = 0
    for h in range(5, 20, 2):
        k = h//2
        upper = Q(k*(k+1), h*h)
        top = {Q(0): set(), Q(1, k+1): set()}
        for t, w in rows(h):
            count += 1
            assert sum(w) == 1 and min(w) >= 0
            assert min(w[i-1]+w[i] for i in range(h)) == t
            distance = score(w)
            assert distance <= upper * (1-k*t)
            assert (distance == upper * (1-k*t)) == (t in top)
            if t in top:
                u = [sum(w[:i])-Q(i, h) for i in range(h)]
                order = sorted(range(h), key=u.__getitem__)
                assert u[order[-k]] > u[order[-k-1]]
                top[t].add(frozenset(order[-k:]))
        atoms, covers = top.values()
        assert len(atoms) == len(covers) == h and atoms.isdisjoint(covers)
    print('2/h envelope: odd h from 5 to 19,', count, 'normalized vertices')


def profile_fifths():
    """Certify the whole one-row curve, using convexity between knots."""
    h = 5
    points = sorted((Q(2, h)-t, w) for t, w in rows(h))
    knots = [(Q(0), Q(0)), (Q(1, 15), Q(2, 25)), (Q(1, 10), Q(2, 25)),
             (Q(1, 5), Q(3, 25)), (Q(2, 5), Q(6, 25))]
    assert {x for x, _ in points} <= {x for x, _ in knots}
    for (a, A), (b, B) in zip(knots, knots[1:]):
        attained = False
        for p, q in combinations(points, 2):
            if not p[0] <= a < b <= q[0]:
                continue
            # A slice vertex lies on an edge. Test all segments, which
            # include those edges. Endpoint bounds suffice by convexity.
            x, y = score(mix(p, q, a)), score(mix(p, q, b))
            assert x <= A and y <= B
            # Midpoint equality forces equality on the whole interval.
            if score(mix(p, q, (a+b)/2)) == (A+B)/2:
                attained = True
        assert attained
    print('2/5 single-row profile verified on four intervals')


def value(h, n):
    """Exact n-row optimum at excess 1/h (n counts pairs)."""
    v = Q(h-1, h*n)
    # Scale every row by 1/V. Its two-cell sums must be at least x-1,
    # with x the scaled row mass. The vertices are zero, point masses,
    # and normalized cover vertices rescaled to x=1/(1-t).
    points = [(Q(0), (Q(0),)*h)]
    for t, w in rows(h):
        x = 1/(1-t)
        points.append((x, tuple(x*y for y in w)))
    best = {}
    for x, w in points:
        best[x] = max(best.get(x, Q(0)), score(w))

    @lru_cache(None)
    def sliced(x):
        return max([best.get(x, Q(0))] +
                   [score(mix(p, q, x)) for p in points for q in points
                    if p[0] < x < q[0]])

    # A vertex of a product cut by one total-mass equation has at most
    # one nonvertex row. The latter lies on an edge of its row polytope.
    result = Q(-1)
    for masses in combinations_with_replacement(sorted(best), n-1):
        x = 1/v - sum(masses)
        if 0 <= x <= max(best):
            val = v * (sum(best[t] for t in masses) + sliced(x))
            if val > result:
                result, witness = val, sorted([i*v for i in (*masses, x)])
    print(f'2/{h}, excess 1/{h}, {n} pairs: {result}; masses',
          ', '.join(map(str, witness)))
    return result


if __name__ == '__main__':
    family()
    envelope()
    profile_fifths()
    assert [value(5, n) for n in (1, 3, 6)] == [Q(3, 25), Q(17, 125), Q(18, 125)]
    assert [value(13, n) for n in (3, 6)] == [Q(287, 2197), Q(294, 2197)]
