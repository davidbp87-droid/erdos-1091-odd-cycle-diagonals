import itertools, json, sys
graphs=json.load(open("data/graphs.json"))
def d_perm(n,edges):
    adj={i:set() for i in range(n)}
    for u,v in edges: adj[u].add(v); adj[v].add(u)
    best=-1
    for k in range(3,n+1,2):
        for S in itertools.combinations(range(n),k):
            for perm in itertools.permutations(S[1:]):
                if perm[0]>perm[-1]: continue
                cyc=(S[0],)+perm
                if all(cyc[(i+1)%k] in adj[cyc[i]] for i in range(k)):
                    diag=sum(1 for i,j in itertools.combinations(range(k),2)
                             if not (j==i+1 or (i==0 and j==k-1)) and cyc[j] in adj[cyc[i]])
                    best=max(best,diag)
    return best
def d_subset(n,edges):
    adj=[0]*n
    for u,v in edges: adj[u]|=1<<v; adj[v]|=1<<u
    best=-1
    for mask in range(1<<n):
        k=bin(mask).count("1")
        if k<3 or k%2==0: continue
        verts=[i for i in range(n) if mask>>i&1]
        e=sum(1 for u,v in itertools.combinations(verts,2) if adj[u]>>v&1)
        if e-k<=best: continue
        s,others=verts[0],verts[1:]; dp=set()
        for i,v in enumerate(others):
            if adj[s]>>v&1: dp.add((1<<i,v))
        for m in range(1<<len(others)):
            for i,v in enumerate(others):
                if (m,v) not in dp: continue
                for j,w in enumerate(others):
                    if not m>>j&1 and adj[v]>>w&1: dp.add((m|(1<<j),w))
        full=(1<<len(others))-1
        if any((full,v) in dp and adj[v]>>s&1 for v in others): best=e-k
    return best
def colorable(n,edges,K):
    adj=[set() for _ in range(n)]
    for u,v in edges: adj[u].add(v); adj[v].add(u)
    col=[-1]*n; order=sorted(range(n),key=lambda x:-len(adj[x]))
    def bt(i):
        if i==n: return True
        v=order[i]; used={col[u] for u in adj[v] if col[u]>=0}
        for c in range(K):
            if c not in used:
                col[v]=c
                if bt(i+1): return True
                col[v]=-1
        return False
    return bt(0)
for name,g in graphs.items():
    n,edges=g["n"],[tuple(e) for e in g["edges"]]; es=set(edges)
    tri=sum(1 for t in itertools.combinations(range(n),3)
            if all(tuple(sorted(p)) in es for p in itertools.combinations(t,2)))
    k4=sum(1 for t in itertools.combinations(range(n),4)
           if all(tuple(sorted(p)) in es for p in itertools.combinations(t,2)))
    assert tri==g["triangles"] and k4==g["K4"]==0
    assert colorable(n,edges,4) and not colorable(n,edges,3)
    col=g["coloring"]; assert all(col[u]!=col[v] for u,v in edges)
    d2=d_subset(n,edges); assert d2==g["d"],(name,d2)
    msg=f"{name}: n={n} e={len(edges)} tri={tri} chi=4 d={d2} (subset-DP)"
    if n<=11:
        d1=d_perm(n,edges); assert d1==d2; msg+=f" d={d1} (permutations)"
    print(msg,"OK")
# negative control: add a diagonal-rich edge / tamper d
g=graphs["wheel_W5"]
assert d_subset(g["n"],[tuple(e) for e in g["edges"]])!=3
print("negative control (wheel d!=3) OK")
print("PASS")
