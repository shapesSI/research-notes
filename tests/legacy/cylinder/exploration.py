def D_exact(m, H):
    N=1<<m
    full=N-1
    allowed=[0]*N
    for S in range(N):
        Sm1=(S>>1)|((S&1)<<(m-1))
        allowed[S]=full&~(S|Sm1)
    v=[1]*N
    out=[]
    for h in range(1,H+1):
        out.append(sum(v))
        if h<H:
            g=[0]*N
            for S,val in enumerate(v):
                if val:
                    g[allowed[S]]+=val
            for b in range(m):
                bit=1<<b
                for M in range(N):
                    if not (M&bit):
                        g[M]+=g[M|bit]
            v=g
    return out

def v2(x):
    if x==0: return None
    return (x & -x).bit_length()-1

H=120
V={}
D={}
for m in range(1,12):
    seq=D_exact(m,H)
    D[m]=seq
    V[m]=[v2(x) for x in seq]
    print("m",m,"done")

print("\n--- m=9 v2 first 60 ---")
print(V[9][:60])
print("all 5 from h=17..120?", all(x==5 for x in V[9][16:]))
print("\n--- m=3 v2 ---")
print(V[3][:60])
print("\n--- m=6 v2 ---")
print(V[6][:60])
print("\n--- m=12? skip ---")
