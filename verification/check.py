from math import comb, sqrt, ceil, erfc
from itertools import accumulate

for n in (80, 240, 640, 1600):
    m, K = n//2, n//4
    d = ceil(.25*sqrt(n))
    a = [comb(m,k) for k in range(K+1)]
    b = a[::-1]
    V = list(accumulate(a))
    rank = [min(x,y) for x,y in zip(a,b)]
    denom = comb(n,K)
    assert sum(x*y for x,y in zip(a,b)) == denom
    used = 0
    low = high = 0.
    for k in sorted(range(K+1),key=rank.__getitem__):
        used += rank[k]
        mass = (a[k]*b[k])/denom
        v = V[k-d] if k >= d else 0
        if used <= v:
            low += mass
        ratio = (v*(a[k]+b[k]))/(a[k]*b[k]+1)
        high += mass*min(1.,sqrt(ratio))
    assert 0 <= low <= high+1e-12 <= 1+1e-10
    print(n, round(low,6), round(high,6))
print("Limiting probability", round(.5*erfc(.25/sqrt(2*.25*.75)),6))
