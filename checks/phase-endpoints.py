"""Supplementary checks with Python 3.12 or newer. Use assertions."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, factorial as fac, cos, sin, asin, pi, sqrt, exp
from random import Random
if not __debug__: raise RuntimeError("Enable assertions.")
rng=Random(112713)

def med(a):
    b=sorted(a);n=len(a)//2
    return sum(b[-n:])-sum(b[:n])

def circle():
    count=jump=0
    for h in range(3,65):
        for a in range(1,(h+1)//2):
            if gcd(a,h)!=1:continue
            l=pow(a,-1,h)
            # Scaled sawtooth u with one jump after 0 in steps of a.
            u=[(-i*l)%h for i in range(h)]
            d=[u[(i+1)%h]-u[i] for i in range(h)]
            assert d.count(h-l)==l and d.count(-l)==h-l
            assert med(u)==h*h//4
            for i in range(1,h):
                assert med([x+y for x,y in zip(u,u[i:]+u[:i])])<2*med(u)
            jump+=1
            if h>8:continue
            for w in product(range(3),repeat=h):
                s=sum(w)
                if not s:continue
                t=[sum(w[(i+j)%h] for j in range(a)) for i in range(h)]
                V=s-min(t)
                # Both the least feasible cap and a strictly looser cap.
                U=[h*sum(w[:i])-i*s for i in range(h)]
                D=med(U)
                assert D<=s*(h*h//4)
                assert (D==s*(h*h//4))==(max(w)==s)
                for cap in (V,V+1):
                    g=[v-s+cap for v in t]; B=sum(g)
                    assert B==h*cap-(h-a)*s
                    assert D<=B*(h*h//4)
                    assert (D==B*(h*h//4))==(sum(bool(v) for v in g)<=1)
                    if D==B*(h*h//4):assert s>=l*B
                    count+=1
    print('10 sawtooth grids',jump,'weighted cap tests',count)

def endpoints():
    count = 0
    for h in range(3, 48):
        for a in range(1, (h - 1) // 2 + 1):
            if gcd(a, h) != 1:
                continue
            ell = pow(a, -1, h)
            Q = [F((-ell * i) % h, h) for i in range(h)]
            # Row of mass one with a single block slack at position zero.
            for delta in (F(0), F(1, 3 * ell * h), F(1, ell * h)):
                B = h * delta
                u = [B * x for x in Q]
                w = [F(1, h) + u[(i + 1) % h] - u[i] for i in range(h)]
                g = [sum(w[(i + t) % h] for t in range(a)) - F(a, h) + delta
                     for i in range(h)]
                assert sum(w) == 1 and min(w) >= 0
                assert g[0] == B and not any(g[1:])
                upper = sorted(u)[-(h // 2):]
                lower = sorted(u)[:h // 2]
                assert (sum(upper) - sum(lower)) / h == F(h * h // 4, h) * delta
                count += 1
            delta = F(1, ell * h) + F(1, h * h)
            w = [F(1, h) + h * delta * (Q[(i + 1) % h] - Q[i]) for i in range(h)]
            assert min(w) < 0
    print("Rational one-row constructions", count)

circle()
endpoints()
