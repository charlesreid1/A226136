# b-file for A226136: a(n), n = 1..1000, from the g.f. x(1+x)(1+x^2)^2/(1-x-x^3) (Theorem 1(a)),
# checked against the BFS generations of S (as in a226136.py) for n <= 34. Writes ../data/b226136.txt.
from math import gcd
import os
N=1000
p=[0,1,1,2,2,1,1]                          # x(1+x)(1+x^2)^2 = x + x^2 + 2x^3 + 2x^4 + x^5 + x^6
c=[0]*(N+1)
for n in range(1,N+1):
    c[n]=(p[n] if n<len(p) else 0)+c[n-1]+(c[n-3] if n>=3 else 0)
def norm(p,q):
    if q<0: p,q=-p,-q
    g=gcd(p,q); return (p//g,q//g)
M=34
seen={(1,1)}; g=[[(1,1)]]
for n in range(2,M+1):
    new=[]
    for (p_,q) in g[-1]:
        for x in ([norm(p_+q,q)] + ([norm(-q,p_)] if p_!=0 else [])):
            if x not in seen: seen.add(x); new.append(x)
    g.append(new)
f=[x for gen in g for x in gen]
pos={x:i+1 for i,x in enumerate(f)}
print("g.f. matches BFS positions for n <= %d:"%M, all(pos[(n,1)]==c[n] for n in range(1,M+1)))
print("a(1..10) =",c[1:11])
print("digits of a(%d):"%N,len(str(c[N])))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","data","b226136.txt"),"w") as out:
    for n in range(1,N+1): out.write("%d %d\n"%(n,c[n]))
