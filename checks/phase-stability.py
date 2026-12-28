"""Cyclic integer grids. Exact counts with transport in units of 1/(mass*grid).
The cost for two measures on a cyclic grid is the sum of absolute imbalances
after optimizing the circulation by subtracting a median."""
from itertools import product
from math import gcd
assert __debug__
tests=sharp=0
for n in range(4,11):
    for p in range(1,(n-1)//2+1):
        q=n//gcd(n,p)
        for a in product(range(3 if n<=7 else 2),repeat=n):
            m=sum(a)
            if not m: continue
            F=[sum(a[(i-h)%n] for h in range(1,p+1)) for i in range(n)]
            t=p*m-n*min(F)
            assert sum(F)==m*p and t>=0
            # For cost from the measure to its translate, the primitive is F.
            mid=sorted(F)[n//2]
            C=sum(abs(f-mid) for f in F)
            assert C<=t
            assert (C==0)==all(a[i]==a[(i-p)%n] for i in range(n))
            # Orbit average has masses in units 1/(m*q).
            b=[sum(a[(i-k*p)%n] for k in range(q)) for i in range(n)]
            diff=[a[i]*q-b[i] for i in range(n)]
            H=[sum(diff[:i]) for i in range(n)]
            mid=sorted(H)[n//2]
            D=sum(abs(h-mid) for h in H)
            assert D<=(q*q//4)*t
            if C==t and C>0:sharp+=1
            tests+=1
print("Weighted grid tests",tests,"nonzero equalities for the improved one-step bound",sharp)
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache

# The arithmetic is tested on the full arc range (0,1/2).
# Fractions outside the equal-rank matrix phase range are tests of the circle lemma.
grids=dirichlet=0
for h in range(3,75):
    for a in range(1,(h+1)//2):
        if gcd(h,a)!=1:continue
        l=pow(a,-1,h)
        assert (a*l)%h==1 and 0<l<h
        u=F(h//2,h)
        assert h*(u-u*u)==F(h*h//4,h)
        for i in range(5):
            shift=F(i,5*h)
            mu=sum(u-u*u-min(u,min(x,1-x)) for x in
                   ((F(j,h)+shift)%1 for j in range(h)))
            assert not mu
        for t in (F(0),F(1,2),F(1)):
            delta=t/(l*h)
            closed=(1-t)*F(a,h)+t*F(a*l//h,l)
            assert closed==F(a,h)-delta
            assert t*(u-u*u)/l==F(h*h//4,h)*delta
            grids+=1
        # D of a rational rotation needs at most the first h-1 denominators.
        r=lambda q:min(a*q%h,-a*q%h)
        for delta in (F(1,h*h),F(2,h*h),F(1,10),F(1)):
            D=max(min(F(1,q),delta*h/r(q)) for q in range(1,h))
            M=int(D/delta)
            q=min(range(1,min(h,M)+1),key=lambda j:(r(j),j))
            e=F(r(q),h)
            assert q*e<1 and q*delta<=D and (not e or F(1,q)<=D)
            bound=F(q*q//4,q)*delta+(F(1,3*q) if e else 0)
            assert bound<=F(7,12)*D
            dirichlet+=1
print("Inverse-grid witnesses",grids,"Dirichlet comparisons",dirichlet)

# Exact vertex check of the finite stability program. Scale all rows by
# 1/V, so every complement block has cap 1. The constraints are a product
# of row polytopes with one total-mass equality. At a vertex, all but at
# most one row must be row vertices. The remaining row is a vertex in a
# fixed-mass slice. This lets us test all linear objectives simultaneously.
def invert(system):
    a=[list(map(F,l))+[F(r)] for l,r in system]
    for i in range(len(a)):
        p=next((j for j in range(i,len(a)) if a[j][i]),None)
        if p is None:return
        a[i],a[p]=a[p],a[i]
        a[i]=[x/a[i][i] for x in a[i]]
        for j in range(len(a)):
            if j!=i and a[j][i]:
                a[j]=[x-a[j][i]*y for x,y in zip(a[j],a[i])]
    return tuple(l[-1] for l in a)

def value(z):
    h=len(z);m=sum(z)
    u=sorted(sum(z[:i])-i*m/h for i in range(h))
    return sum(abs(x-u[h//2]) for x in u)/h

@lru_cache(None)
def rows(h,p,total=None):
    cap=[(tuple(int((i-j)%h>=p) for i in range(h)),1) for j in range(h)]
    pos=[(tuple(int(i==j) for i in range(h)),0) for j in range(h)]
    extra=[] if total is None else [((1,)*h,total)]
    out={}
    for sub in combinations(cap+pos,h-len(extra)):
        x=invert(list(sub)+extra)
        if not x or min(x)<0 or any(sum(u*v for u,v in zip(c,x))>1 for c,_ in cap):continue
        t=sum(x)
        out[t]=max(out.get(t,F(0)),value(x))
    return out

def program(h,p,V,N):
    d={F(0):F(0)}
    for _ in range(N-1):
        g={}
        for x,f in d.items():
            for m,z in rows(h,p).items():
                if x+m<=1/V:g[x+m]=max(g.get(x+m,F(0)),f+z)
        d=g
    possible=[]
    for x,f in d.items():
        y=1/V-x
        if y>F(h,h-p):continue
        for z in rows(h,p,y).values():possible.append((f+z)*V)
    return max(possible)
for h,p in [(3,1),(4,1),(5,2)]:
    stop=F(1,h*pow(p,-1,h))
    for d in [F(0),stop/2,stop,2*stop,F(1)]:
        best=program(h,p,(1-F(p,h)+d)/3,3)
        if d<=stop:assert best==F(h*h//4,h)*d
        if p==1:assert best==F(h*h//4,h*h)*min(h*d,1)
        if d>=F(p,h):assert best==F(h*h//4,h*h)
        if (h,p)==(5,2):print("Three-row circle control, 2/5, excess",d,"maximum",best)
print("Exact program controls",15)
