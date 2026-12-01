# BFS generations of S: 1 in S; x -> x+1, x -> -1/x (x != 0). Rationals as reduced (p,q), q>0.
from math import gcd
def norm(p,q):
    if q<0: p,q=-p,-q
    g=gcd(p,q); return (p//g,q//g)
N=34
seen={(1,1)}; g=[[(1,1)]]
for n in range(2,N+1):
    new=[]
    for (p,q) in g[-1]:
        for c in ([norm(p+q,q)] + ([norm(-q,p)] if p!=0 else [])):
            if c not in seen: seen.add(c); new.append(c)
    g.append(new)
s=[len(x) for x in g]                      # s[k-1] = |g(k)|
a=[1+sum(s[:k-1]) for k in range(1,N+1)]   # a(k) if integer k is first in g(k)
first_ok=all(g[k-1][0]==(k,1) for k in range(1,N+1))
print("integer k is first element of g(k), k<=%d:"%N, first_ok)
print("s =",s[:15])
print("a =",a[:15])
print("a(n)=a(n-1)+a(n-3) fails at n:",[n for n in range(4,N+1) if a[n-1]!=a[n-2]+a[n-4]])
print("s(n)=s(n-1)+s(n-3) fails at n:",[n for n in range(4,N+1) if s[n-1]!=s[n-2]+s[n-4]])
