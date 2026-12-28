"""Exact checks for the exceptional-face and extra-circuit examples."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError('Enable assertions.')

def cells(k, rows):
    h = k*(k+2)
    a = (h-1)//2
    c = 1-F(a,h)
    def reciprocal(q):
        return 1/(c+F((q*a)%h,q*h))
    lo,hi = reciprocal(k),reciprocal(k+2)
    assert reciprocal(1)==1
    return [((rows-i+i*lo)/rows,(rows-i+i*hi)/rows) for i in range(rows+1)]

total=0
for k in range(3,62,2):
    h=k*(k+2)
    for n in (1,2,3,4,5,6,7,8,(h-3)//4,(h+1)//4,(h-3)//2):
        intervals=cells(k,n)
        gaps=[x[0]-y[1] for x,y in zip(intervals[1:],intervals) if x[0]>y[1]]
        assert len(gaps)==min(n,(h-3)//4)
        assert max(gaps)==F(k-1,n*(k+1))
        total+=1
print('Exceptional face comparisons:',total)
for delta,contact in ((F(1,10),True),(F(1,7),False)):
    size=1/(F(8,15)+delta)
    assert any(a<=size<=b for a,b in cells(3,3))==contact
    assert (18*size).denominator>1
    print('Three rows, deficit',delta,'total reciprocal',3*size,'attains',contact)

# Use units of 1/84 turn. Run through all arc starts and cut locations.
atoms=[(24*j+12-j)%84 for j in range(11)]
assert len(set(atoms))==11
m=min(sum(0<(i-r)%84<=24 for i in atoms) for r in range(84))
assert F(2,7)-F(m,11)==F(1,77)
for r in range(84):
    d=[7*sum(0<(i-r)%84<=12*j for i in atoms)-11*j for j in range(7)]
    md=sorted(d)[3]
    assert F(sum(abs(x-md) for x in d),7*7*11)==F(12,539)
print('Extra circuit: 84 offsets passed.')
