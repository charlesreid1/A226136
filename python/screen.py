# Screen the A226080-guide trees: compute generation sizes, look for a linear recurrence.
from fractions import Fraction as F
import sys
def bm(s):
    # Berlekamp-Massey over Q: shortest recurrence for s
    s=[F(x) for x in s]; C=[F(1)]; B=[F(1)]; L=0; m=1; b=F(1)
    for n in range(len(s)):
        d=s[n]+sum(C[i]*s[n-i] for i in range(1,L+1))
        if d==0: m+=1; continue
        T=C[:]; coef=d/b
        C=C+[F(0)]*(len(B)+m-len(C))
        for i in range(len(B)): C[i+m]-=coef*B[i]
        if 2*L<=n: L=n+1-L; B=T; b=d; m=1
        else: m+=1
    return L,[-c for c in C[1:L+1]]
def gens(seed,maps,cap=3_000_000,maxg=60):
    seen=set(seed); cur=list(seed); out=[len(cur)]
    while len(out)<maxg and len(seen)<cap:
        new=[]
        for x in cur:
            for f in maps:
                try: y=f(x)
                except ZeroDivisionError: continue
                if y is not None and y not in seen: seen.add(y); new.append(y)
        cur=new; out.append(len(new))
    return out
def inv(k): return lambda x: F(k)/x
I=F
trees=[
 ("A232559 (1, x+1, 2x)",[1],[lambda x:x+1,lambda x:2*x]),
 ("A232561 (1, x+1, 3x)",[1],[lambda x:x+1,lambda x:3*x]),
 ("A243573 (1, x+1, 4x)",[1],[lambda x:x+1,lambda x:4*x]),
 ("A243610 (1, 2x, 1-x)",[1],[lambda x:2*x,lambda x:1-x]),
 ("A232723 (0, 2x, 1-x)",[0],[lambda x:2*x,lambda x:1-x]),
 ("A242364 (1, 2x, 1-x, 2-x)",[1],[lambda x:2*x,lambda x:1-x,lambda x:2-x]),
 ("A226080 (1, x+1, 1/x)",[I(1)],[lambda x:x+1,inv(1)]),
 ("A243848 (1, x+1, 2/x)",[I(1)],[lambda x:x+1,inv(2)]),
 ("A243851 (1, x+1, 3/x)",[I(1)],[lambda x:x+1,inv(3)]),
 ("A243854 (1, x+1, 4/x)",[I(1)],[lambda x:x+1,inv(4)]),
 ("A243574 (1, 1/x, 1/(x+1))",[I(1)],[inv(1),lambda x:1/(x+1)]),
 ("A241837 ({1,2,3}, x+4, 12/x)",[I(1),I(2),I(3)],[lambda x:x+4,inv(12)]),
 ("A242361 (1, 1+1/x, 1/x)",[I(1)],[lambda x:1+1/x,inv(1)]),
 ("A243613 (0, x+1, x/(x+1))",[I(0)],[lambda x:x+1,lambda x:x/(x+1)]),
 ("A243611 (0, x+1, -1/(x+1))",[I(0)],[lambda x:x+1,lambda x:-1/(x+1)]),
 ("A226130 (1, x+1, -1/x)",[I(1)],[lambda x:x+1,inv(-1)]),
 ("A243712 ({1,2,3}, x+1, 1/(x+1))",[I(1),I(2),I(3)],[lambda x:x+1,lambda x:1/(x+1)]),
 ("A243730 ({1..4}, x+1, 1/(x+1))",[I(k) for k in range(1,5)],[lambda x:x+1,lambda x:1/(x+1)]),
 ("A243732 ({1..5}, x+1, 1/(x+1))",[I(k) for k in range(1,6)],[lambda x:x+1,lambda x:1/(x+1)]),
 ("A243925 (1, x+1, -2/x)",[I(1)],[lambda x:x+1,inv(-2)]),
 ("A243928 (1, x+1, -3/x)",[I(1)],[lambda x:x+1,inv(-3)]),
 ("A243924 (0, x+1, ix)",[0j],[lambda x:x+1,lambda x:x*1j]),
]
for name,seed,maps in trees:
    s=gens(seed,maps)
    L,c=bm(s); n=len(s)
    verdict=("recurrence order %d: %s"%(L,[str(x) for x in c])) if 2*L+6<=n else "no short recurrence found"
    print(f"{name}\n   {n} gens: {s[:22]}{' ...' if n>22 else ''}\n   {verdict}")
    sys.stdout.flush()
