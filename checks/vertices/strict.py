"""Exact checks for folded heights and the final slide. Run with Python 3, assertions enabled."""
from math import gcd
import sys
def mad(v):
    m=sorted(v)[len(v)//2]
    return sum(abs(x-m) for x in v)
def test(a,h,k,r):
    S=[j*a%h for j in range(k)]
    D=[-k*i for i in range(h)]
    jump=[0]*h
    for j in S:jump[j]=h
    d=0
    for i,z in enumerate(jump):
        D[i]+=d; d+=z
    M=h-k-(k-1)*r
    assert all(D[t]+D[(1+(k-1)*a-t)%h]==M for t in range(h))
    assert all(D[j*a%h]==-r*j for j in range(k))
    assert all(D[(1-a+i)%h]==r-k-k*i for i in range(r))
    assert all(D[(1+i)%h]==h-k-k*i for i in range(r))
    assert k+r<=h
    if k<3 or r<2:return 0
    g=gcd(k,h);assert r%g==0
    old=mad(D)
    V=D[:]
    for j in range(1,k):
        V[S[k-j]]+=h
        assert mad(V)<old
        if 2*j>k:continue
        n=k-2*j
        def W(t):return sum(abs(2*u-M-2*t) for u in D)
        def bound(t):return 2*(t*t+(t%g)*(g-t%g))
        base=W(0)
        assert W(j)-base<=bound(j)
        assert W(k-j)-base<=bound(k-j)
        G=[min(h,max(-h,n+r*(k-1-2*i)))for i in range(k)]
        assert 2*sum(G)==W(k-j)-W(j)
        T=j*sum(G)-k*sum(G[-j:])
        assert T>k*(j*(k-j)+j%g*(g-j%g))
        assert T>=k*sum(min(h,r*(n+2*u-1)-n)for u in range(1,j+1))
    return k-1
def main(H):
    angles=records=slides=0
    for h in range(3,H+1):
        for a in range(1,(h+1)//2):
            if gcd(a,h)!=1:continue
            angles+=1;r=h
            for k in range(1,h):
                if k*a%h>=r:continue
                records+=1;r=k*a%h
                slides+=test(a,h,k,r)
    print(f'h <= {H}, reduced 0<a/h<1/2: {angles} angles, {records} record laws, {slides} strict suffix slides, passed')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    main(int(sys.argv[1]) if len(sys.argv)==2 else 80)
