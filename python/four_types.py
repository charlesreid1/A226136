# Check the 4-type rule: A -T-> A, A -S-> C, C -T-> B, B -T-> A, B -S-> D; every other child is old.
from math import gcd
def norm(p,q):
    if q<0: p,q=-p,-q
    g=gcd(p,q); return (p//g,q//g)
rule={'A':{'T':'A','S':'C'},'C':{'T':'B'},'B':{'T':'A','S':'D'},'D':{}}
N=30; seen={(1,1)}; gen=[[((1,1),'A')]]; bad=[]
for n in range(2,N+1):
    new=[]
    for (p,q),t in gen[-1]:
        kids={'T':norm(p+q,q)}
        if p!=0: kids['S']=norm(-q,p)
        for e in ('T','S'):
            if e not in kids: continue
            c=kids[e]; isnew=c not in seen
            if isnew!=(e in rule[t]): bad.append((n,(p,q),t,e,c,isnew))
            if isnew: seen.add(c); new.append((c,rule[t].get(e,'?')))
    gen.append(new)
print("rule violations:",bad)
