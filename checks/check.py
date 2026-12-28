"""Exact tests. Run python -I -B -S check.py"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import runpy
lib=runpy.run_path(str(Path(__file__).with_name("records")/"skip.py"))
records,fast,direct=(lib[n] for n in ['records','fast','direct'])
def formula(q,r,h):
    g=gcd(q,r)
    f=q*r-q-r
    k=1-g*g if (f+h)//g%2 else 1+2*g*g
    num=3*h*h+(q*q-1)*(r*r-1)-k
    assert num%12==0
    minus=0
    for x in range(r):
        b=f-h-2*q*x
        if b<=0:break
        n=(b+2*r-1)//(2*r)
        minus+=n*(b-r*(n-1))
    return num//12-2*minus
def hull(a,h):
    v=[(F(0),F(0),h)]
    for q,r in reversed(list(records(a,h))):
        x,y=F(r,q*h),F(fast(h,q,r),q*h*h)
        while len(v)>1:
            u,s,_=v[-2];w,t,_=v[-1]
            if (y-t)*(w-u)<(t-s)*(x-w):break
            v.pop()
        v.append((x,y,q))
    return v
def check_bend():
    a,h=227,1374
    v=hull(a,h)
    j=next(i for i,row in enumerate(v) if row[2]==224)
    u,s,_=v[j];w,t,z=v[j+1]
    assert z==97
    for q,y in [(97,1229497),(103,904479),(109,590769),(224,863424),(339,1114449)]:
        assert fast(h,q,q*a%h)==direct(a,h,q)==formula(q,q*a%h,h)==y
    gap=s+(t-s)*(F(11,h*109)-u)/(w-u)-F(590769,109*h*h)
    assert gap==F(125,51444621)
    assert all(q in [k for k,_ in records(a,h)] for q in [97,103,109,224,339])
    print('Bend at 227/1374, q=109. Verified supporting gap',gap)
def score(H):
    H=sorted(H)
    return sum(abs(x-H[len(H)//2]) for x in H)
def heights(X,h):
    c=set(X);y=0;v=[]
    for t in range(h):
        v.append(y)
        y+=h*(t in c)-len(X)
    assert not y
    return v
def cycles(a,h):
    def visit(t,seen,marks):
        for step in (a,-1):
            u=(t+step)%h
            M=marks+(t,) if step==a else marks
            if u==0:
                if M:yield M
            elif not (seen>>u)&1:yield from visit(u,seen|(1<<u),M)
    yield from visit(0,1,())

def run():
    check_bend()
    angles=count=common=ncycles=tied=0
    for h in range(3,161):
        for a in range(1,(h+1)//2):
            if gcd(a,h)!=1:continue
            angles+=1
            for q,r in records(a,h):
                y=direct(a,h,q)
                assert y==fast(h,q,r)==formula(q,r,h)
                count+=1;common+=gcd(q,h)>1
                if h==2*a+1:
                    m=q//2
                    alpha=F((m+1)*r%q,q)
                    assert y==F(h,8)*(h*q-q*q+F(h,q)-1)+F(h-q,4)+2*q*alpha*(1-alpha)
            if h>24:continue
            v=hull(a,h)
            for C in cycles(a,h):
                q=len(C)
                x,y=F(a*q%h,q*h),F(score(heights(C,h)),q*h*h)
                ncycles+=1
                for (u,s,_),(w,t,_) in zip(v,v[1:]):
                    if not u<=x<=w:continue
                    upper=s+(t-s)*(x-u)/(w-u)
                    assert y<=upper
                    if u>0 and upper==y:
                        tied+=1
                        assert q in dict(records(a,h))
                        assert any(all((j+a*i)%h in C for i in range(q))for j in C)
                    break
                else:raise AssertionError
    print(angles,'angles through h=160,',count,'positive records,',common,'noncoprime.')
    print(ncycles,'cycles anchored at zero through h=24,',tied,'on a positive-intercept face.')
    for k in range(3,62,2):
        h=k*(k+2);a=h//2
        v=hull(a,h)
        assert v[-2][-1]==k+2
        Y,Z=[heights([j*a%h for j in range(q)],h)for q in [k,k+2]]
        assert score([y+z for y,z in zip(Y,Z)])==score(Y)+score(Z)
    print('Exceptional intervals checked at all 30 odd k from 3 through 61.')
    print('All checks passed.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Use assertions.")
    run()
