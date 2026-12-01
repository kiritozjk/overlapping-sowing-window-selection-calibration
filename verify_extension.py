"""B09 extension: deterministic exhaustive support check + LP check.
Run with Python 3, NumPy and SciPy. No external data required.
"""
from itertools import product, groupby
from random import Random
import numpy as np
from scipy.optimize import linprog


def support_from_rain(w,k,m):
    # 1 denotes wet; 0 denotes dry. Candidate i uses days i,...,i+w-1.
    return {tuple(int(not any(all(x==0 for x in rain[j:j+k])
                              for j in range(i,i+w-k+1))) for i in range(m))
            for rain in product((0,1), repeat=m+w-1)}


def support_from_runs(w,k,m):
    L=w-k+1; U=max(1,k-L+1)
    out=set()
    for x in product((0,1),repeat=m):
        runs=[(v,len(list(g))) for v,g in groupby(x)]
        if all(n >= (U if v else L) for v,n in runs[1:-1]):
            out.add(x)
    return out


def coherent(p,L,U,tol=1e-9):
    p=np.asarray(p)
    if np.any(p < -tol) or np.any(p > 1+tol): return False
    up=np.maximum(np.diff(p),0); down=np.maximum(-np.diff(p),0)
    return all(p[i]+sum(down[max(0,i-L):i])<=1+tol and
               p[i]>=sum(up[max(0,i-U):i])-tol for i in range(len(p)))


def lp_feasible(p,states):
    X=np.asarray(sorted(states),dtype=float).T
    ans=linprog(np.zeros(X.shape[1]),A_eq=np.vstack([np.ones(X.shape[1]),X]),
                b_eq=np.r_[1,p],bounds=(0,None),method='highs')
    assert ans.status in (0,2),ans.message
    return ans.success


def main():
    exact=0; n_rain=0; n_state=0; cases=[]
    for w in range(1,7):
        for k in range(1,w+1):
            for m in range(1,8):
                a=support_from_rain(w,k,m); b=support_from_runs(w,k,m)
                assert a==b,(w,k,m,a^b)
                exact+=1; n_rain+=2**(m+w-1); n_state+=len(a)
                if m==7: cases.append((w,k,m,b))
    # Check L=15 (original 21-day, 7-day-dry window) over several horizons,
    # including a horizon permitting more than one success run.
    # Enumerate via runs by recursion, not 2**m brute force.
    def run_states(L,U,m):
        def rec(prefix,remain):
            if not remain:
                yield prefix; return
            v=1-prefix[-1] if prefix else 0
            for vv in ([0,1] if not prefix else [v]):
                for n in range(1,remain+1):
                    if prefix and n<remain and n<(U if vv else L): continue
                    yield from rec(prefix+(vv,)*n,remain-n)
        return set(rec((),m))
    for m in (7,16,17,21): cases.append((21,7,m,run_states(15,1,m)))
    rng=Random(20261201); total=positive=negative=0
    for w,k,m,states in cases:
        L=w-k+1; U=max(1,k-L+1); ss=sorted(states)
        for j in range(42):
            if j%2==0:
                p=np.mean([ss[rng.randrange(len(ss))] for _ in range(7)],axis=0)
            else:
                p=np.array([rng.randrange(11)/10 for _ in range(m)])
            a=coherent(p,L,U); b=lp_feasible(p,states)
            assert a==b,(w,k,m,p,a,b)
            total+=1; positive+=a; negative+=not a
    print(f'EXACT SUPPORT: {exact} parameter triples; {n_rain} rainfall trajectories; {n_state} distinct-support counts (summed); all matched.')
    print(f'COHERENCE LP: {total} cases; {positive} feasible; {negative} infeasible; 0 mismatches.')


if __name__=='__main__': main()
