"""Small exact fixtures for the proposed terminal-BSC locality theorem.

These fixtures verify finite likelihood identities, not asymptotic optimality.
Python standard library only.
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt, log
import json

P = F(1, 4)
R = (1-P)/P

def parity(a, x):
    return (a & x).bit_count() % 2

def obs(a, x, y):
    return (1-P) if parity(a, x) == y else P

def bhattacharyya_fixture(n=2, m=3):
    v = [0.0, 0.0]
    count = 0
    upper = (0.5+sqrt(float(P*(1-P))))**m
    for x in range(1<<n):
        for z in range(1<<n):
            if x == z:
                continue
            bc = 0.0
            err = F(0)
            for masks in product(range(1<<n), repeat=m):
                for ys in product(range(2),repeat=m):
                    px = pz = F(1)
                    for a,y in zip(masks,ys):
                        px *= obs(a,x,y)
                        pz *= obs(a,z,y)
                    bc += sqrt(float(px*pz)) / (1<<n)**m
                    if pz >= px:
                        err += px / (1<<n)**m
            assert abs(bc-upper)<1e-12
            assert float(err)<=upper+1e-12
            v[0] = max(v[0],abs(bc-upper))
            v[1] = max(v[1],float(err))
            count+=1
    return dict(pairs=count, bhattacharyya=upper, identity_max_abs_error=v[0], max_pairwise_tie_or_error=v[1])

def adaptive_queries(ys):
    # Fixed budget: query paths depend on prior reports, always one witness box.
    i=0
    out=[]
    for k,y in enumerate(ys):
        out.append(i)
        i=(i+1+y+k)%3
    return out

def posterior_fixture(m=6):
    pi=F(1,16)
    count=0
    bound_min=1
    for ys in product(range(2),repeat=m):
        q=adaptive_queries(ys)
        counts=[q.count(i) for i in range(3)]
        probs={}
        for xs in product(range(2),repeat=3):
            prob=F(1)
            for x in xs:
                prob *= pi if x else 1-pi
            for i,y in zip(q,ys):
                prob *= 1-P if xs[i]==y else P
            probs[xs]=prob
        norm=sum(probs.values())
        for xs in probs:
            probs[xs]/=norm
        marg=[sum(prob for xs,prob in probs.items() if xs[i]) for i in range(3)]
        for xs,prob in probs.items():
            pp=F(1)
            for i,x in enumerate(xs):
                pp*=marg[i] if x else 1-marg[i]
            assert prob==pp
        posterior_bound=F(1)
        for i,m_i in enumerate(counts):
            assert min(marg[i],1-marg[i]) >= pi/R**m_i
            posterior_bound*=1-pi/R**m_i
        best=max(probs.values())
        assert best <= posterior_bound
        bound_min=min(bound_min,float(posterior_bound-best))
        count+=1
    return dict(transcripts=count, posterior_factorization_exact=True, min_gap_to_product_bound=bound_min)

def sprt_fixture(limit=500):
    # Evolving unabsorbed mass at (j,k): j ones among k total.
    # LR is 2^j (2/3)^(k-j), both thresholds at 32 or 1/32.
    outputs={}
    for label,pr in [('zero',P),('nonzero',F(1,2))]:
        dist={0:F(1)}
        lo=hi=F(0)
        lo_thr=F(1,32); hi_thr=F(32)
        expected_stop=F(0)
        for k in range(1,limit+1):
            expected_stop+=sum(dist.values())
            nxt={}
            for j,old in dist.items():
                for y,prob_y in [(0,1-pr),(1,pr)]:
                    jj=j+y
                    prob=old*prob_y
                    lr=F(2)**jj*F(2,3)**(k-jj)
                    if lr<=lo_thr:
                        lo+=prob
                    elif lr>=hi_thr:
                        hi+=prob
                    else:
                        nxt[jj]=nxt.get(jj,F(0))+prob
            dist=nxt
        rem=sum(dist.values())
        assert lo+hi+rem==1
        bad = hi if label=='zero' else lo
        # Include every unresolved trajectory as an adverse possible outcome.
        assert bad+rem<=F(1,32)
        outputs[label]=dict(wrong_boundary=float(bad),unresolved_at_cap=float(rem),expected_truncated_queries=float(expected_stop),cap=limit)
    return outputs

def main():
    print(json.dumps(dict(scope='Finite consistency checks, not proof of scaling',
        p=float(P), bhattacharyya=bhattacharyya_fixture(), posterior=posterior_fixture(), sprt=sprt_fixture()),indent=2))
if __name__=='__main__':
    main()
