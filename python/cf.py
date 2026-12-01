# Check the continued-fraction description of the generations against the real BFS.
# Word of x = the moves from 1 that first reach x (first move first). Predicted word:
#   x = 1: empty;  x > 1 with x = [[c1,...,cm]] (backward CF, all ci >= 2): T^(cm-1) S T^c(m-1) ... S T^c1
#   0 <= x < 1: word(1/(1-x))+"ST";  -1 <= x < 0: word(-1/x)+"S";  x < -1: word(x/(1+x))+"STS"
from fractions import Fraction as F
from math import ceil
def cf(x):                                   # ceiling-Euclid expansion of x > 1
    c=[]
    while True:
        a=ceil(x); c.append(a)
        if a==x: return c
        x=1/(a-x)
def word(x):
    if x==1: return ""
    if x>1:
        c=cf(x); return "T"*(c[-1]-1)+"".join("S"+"T"*ci for ci in reversed(c[:-1]))
    if x>=0: return word(1/(1-x))+"ST"
    if x>=-1: return word(-1/x)+"S"
    return word(x/(1+x))+"STS"
N=30
w={F(1):""}; g=[[F(1)]]
for n in range(2,N+1):
    new=[]
    for x in g[-1]:
        for m,c in [("T",x+1)]+([("S",-1/x)] if x!=0 else []):
            if c not in w: w[c]=w[x]+m; new.append(c)
    g.append(new)
bad=[(n,x) for n in range(1,N+1) for x in g[n-1] if word(x)!=w[x] or len(w[x])!=n-1]
print("elements through g(%d):"%N,len(w),"  word or generation mismatches:",bad)
print("x>1 not in generation sum(c)+m-1:",[x for x in w if x>1 and sum(cf(x))+len(cf(x))-1!=len(w[x])+1])
print("7/5 =",cf(F(7,5)),"word",w[F(7,5)])
