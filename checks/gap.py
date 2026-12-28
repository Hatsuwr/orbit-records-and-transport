"""Compute the exact three-row value by testing all masks of forward tails."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from functools import lru_cache

if not __debug__:
    raise RuntimeError('Enable assertions.')

h, a = 15, 7
classes = {}
for bits in product((0,1),repeat=h):
    # Allow disjoint cycles too. The candidate set contains every normalized
    # simple cycle, and every candidate satisfies the actual row constraints.
    k=sum(bits)
    if k:
        count=[sum((bits*2)[i:i+a]) for i in range(h)]
        z=min(count)
        if any(bits[i]+count[(i-a)%h]-z>1 for i in range(h)):
            continue
        denom=k-z
    else:
        denom=1
    mass=F(k,denom)       # in units of the row cap
    heights=tuple(h*sum(bits[:i])-i*k for i in range(h))
    classes.setdefault(mass,[]).append((denom,heights))

def dev(t):
    u=sorted(t)
    return sum(u[8:])-sum(u[:7])

def score(n,v):
    return F(dev(v),h*h*n)

pure={m:max(score(*p) for p in classes[m]) for m in classes}

@lru_cache(None)
def mix(r):
    best=pure.get(r,F(-1))
    for x in classes:
        if x>=r: continue
        for y in classes:
            if y<=r: continue
            t=(r-x)/(y-x)
            den=t.denominator
            p=t.numerator
            for dx,X in classes[x]:
                # The whole second set is shift-closed. Fix the first up to
                # rotation using its increments (heights modulo a constant).
                if min(X) < X[0]:
                    continue
                for dy,Y in classes[y]:
                    val=dev([(den-p)*dy*u+p*dx*v for u,v in zip(X,Y)])
                    bottom=h*h*den*dx*dy
                    if val*best.denominator>best.numerator*bottom:
                        best=F(val,bottom)
    return best

print('Row counts by mass in units of V:',[(str(m),len(classes[m])) for m in sorted(classes)])
for delta,answer in [(F(1,10),F(23,225)),(F(1,7),F(62,525))]:
    cap=(1-F(a,h)+delta)/3
    scores=[]
    for x,y in combinations_with_replacement(sorted(pure),2):
        r=1/cap-x-y
        if min(pure)<=r<=max(pure):
            scores.append((cap*(pure[x]+pure[y]+mix(r)),x,y,r))
    opt,x,y,r=max(scores)
    upper=F(14,225)+F(2,5)*delta
    print('deficit',delta,'S3',opt,'H',upper,'gap',upper-opt,'masses / V',x,y,r)
    assert opt==answer
