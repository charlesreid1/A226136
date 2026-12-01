# Check Kimberling's conjectures in A242364 and A242365: tree (1, 2x, 1-x, 2-x) on the integers.
# Also compares the literal "union" definition in the A242364 comment with BFS that deletes earlier numbers.
F=[0,1]
for i in range(60): F.append(F[-1]+F[-2])
N=31
maps=(lambda x:2*x,lambda x:1-x,lambda x:2-x)
seen={1}; rows=[[1]]                       # BFS, deleting numbers seen earlier
for n in range(2,N+1):
    new=[]
    for x in rows[-1]:
        for y in (f(x) for f in maps):
            if y not in seen: seen.add(y); new.append(y)
    rows.append(new)
union=[{1}]                                 # literal union, no deletion
for n in range(2,N+1): union.append({f(x) for x in union[-1] for f in maps})
print("literal union sizes:",[len(r) for r in union[:10]])
print("BFS-with-deletion sizes:",[len(r) for r in rows[:10]])
bad364=[n for n in range(4,N+1) if not (len(rows[n-1])==2*F[n-1]
        and sum(y>0 for y in rows[n-1])==F[n-1]
        and sum(y%2==0 for y in rows[n-1])==2*F[n-2]
        and sum(y%2 for y in rows[n-1])==2*F[n-3])]
pos=[[y for y in r if y>0] for r in rows]
bad365=[n for n in range(4,N+1) if not (len(pos[n-1])==F[n-1]
        and sum(y%2==0 for y in pos[n-1])==F[n-2]
        and sum(y%2 for y in pos[n-1])==F[n-3])]
print("A242364 conjectures fail at n in 4..%d:"%N,bad364)
print("A242365 conjectures (positive part of g(n)) fail at n in 4..%d:"%N,bad365)
