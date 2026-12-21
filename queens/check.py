"""Offline check of the board definition in Thresholds of Queen covers.
Run with Python 3.9+ using only its standard library. Bit masks include occupied
cells, with the full row, column and both diagonals for each queen.
"""
import argparse
popcount = getattr(int, "bit_count", lambda n: bin(n).count("1"))
from itertools import product, combinations

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def optima(n,q):
    cells=list(product(range(n),repeat=2))
    def lines(i,j):
        return ((0,i),(1,j),(2,i+j),(3,i-j))
    masks={}
    for t,p in enumerate(cells):
        for key in lines(*p):
            masks[key]=masks.get(key,0)|(1<<t)
    reach=[]
    for p in cells:
        a,b,c,d=(masks[k] for k in lines(*p))
        reach.append(a|b|c|d)
    # Each orbit has some queen in this triangular region. Restore all eight
    # symmetries for a comparison of actual sets, without quotienting by symmetry.
    def variants(indices):
        coords=[(2*cells[t][0]+1-n,2*cells[t][1]+1-n) for t in indices]
        for f,g in product((1,-1),repeat=2):
            yield tuple(sorted((f*i,g*j) for i,j in coords))
            yield tuple(sorted((g*j,f*i) for i,j in coords))
    best=-1; places=set(); aligned=False
    for t,(a,b) in enumerate(cells):
        if not b<=a<=(n-1)//2:continue
        mask=reach[t]
        for rest in combinations(range(len(cells)),q-1):
            if t in rest:continue
            cover=mask
            for j in rest:cover |= reach[j]
            score=popcount(cover)
            if score<best:continue
            if score>best:best=score;places.clear();aligned=False
            pts=(t,)+rest
            places.update(variants(pts))
            aligned |= any((reach[i]>>j)&1 for i,j in combinations(pts,2))
    return best,aligned,places

def run(q,limit):
    results={}
    for n in range(2,limit+1):
        best,aligned,places=optima(n,q)
        results[n]=best,aligned,places
        print(q,n,best,int(aligned),len(places),end=' ')
        if n>=4:
            old=results[n-2]
            print(best-old[0],int(places==old[2]))
        else:print('- -')
    print('Last n with an attacking optimum in this range',max(n for n in results if results[n][1]))
    print('Last n with different centered optimal sets at n and n+2 in this range',max(n for n in results if n+2 in results and results[n][2]!=results[n+2][2]))
    return results

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extended', action='store_true', help='also enumerate through n=52 and n=14')
    extended = parser.parse_args().extended
    print('q n best_union any_aligned number_of_optima gain_from_n-2 same_set_as_n-2')
    two=run(2,52 if extended else 13)
    three=run(3,14 if extended else 10)
    assert [(two[n][0],len(two[n][2])) for n in (9,11)] == [(52,32),(68,16)]

def direct_pairs(n):
    # Independently form the union by testing each target. No symmetry reduction.
    cells=tuple(product(range(n), repeat=2))
    seen={p:{(x,y) for x,y in cells if x==p[0] or y==p[1] or abs(x-p[0])==abs(y-p[1])} for p in cells}
    scores={False:-1,True:-1}
    result=set()
    for a,b in combinations(cells,2):
        score=len(seen[a]|seen[b])
        if score>max(scores.values()):result.clear()
        if score>=max(scores.values()):
            result.add(tuple((2*x+1-n,2*y+1-n) for x,y in (a,b)))
        aligned=b in seen[a]
        scores[aligned]=max(score,scores[aligned])
    return scores,result

if __name__=='__main__':
    print('n best_aligned best_nonaligned')
    for n in range(7,14):
        scores,sol=direct_pairs(n)
        assert sol==two[n][2]
        print(n,scores[True],scores[False])

def coverage_formula(n,pts):
    # Coordinates here are doubled centered coordinates, including on even boards.
    x={a for a,b in pts};y={b for a,b in pts}
    d={(a-b)//2 for a,b in pts};s={(a+b)//2 for a,b in pts}
    q=len(pts)
    assert min(map(len,(x,y,d,s)))==q
    assert all(a%2==b%2==(n-1)%2 and max(abs(a),abs(b))*3<=n-1 for a,b in pts)
    hits=sum(((a-b)//2 in d)+((a+b)//2 in s) for a in x for b in y)
    outside=sum((i+j)%2==(n-1)%2 and i+j not in x and j-i not in y for i in d for j in s)
    return 4*q*n-5*q*q-sum(map(abs,d))-sum(map(abs,s))+hits-outside

def ray_union(n,pts):
    # Trace all eight directions by unit steps, independent of the coverage formula.
    covered=set(pts)
    for x,y in pts:
        for u,v in product((-2,0,2),repeat=2):
            if u==v==0:continue
            a,b=x+u,y+v
            while max(abs(a),abs(b))<n:
                covered.add((a,b))
                a+=u;b+=v
    return len(covered)

def compare():
    tests=0
    for n0 in (8,9):
        cells=list(product(range(1-n0,n0,2),repeat=2))
        n=3*(n0-1)+1
        for q in (2,3):
            count=0
            for pts in combinations(cells,q):
                if any(a==c or b==d or abs(a-c)==abs(b-d) for (a,b),(c,d) in combinations(pts,2)):continue
                a=coverage_formula(n,pts)
                assert a==ray_union(n,pts)
                assert a+8*q==coverage_formula(n+2,pts)==ray_union(n+2,pts)
                tests+=1;count+=1
            print('q',q,'board sizes',n,n+2,'nonattacking placements',count)
    assert tests == 38888
    print('Checks of the coverage formula and growth on a pair of boards',tests)
if __name__=='__main__':compare()
