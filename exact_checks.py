"""Exact arithmetic regression checks for Absolute709.tex. No floating point."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd


def dist(t):
    return abs(t-round(t))


def tent(t,h):
    return max(Q(0),1-dist(t)/h)


def H(D,t,h):
    return sum(tent(t*d,h)-tent(t*d+Q(1,2),h) for d in D)


def abs_cube(u,v):
    # Mean of |x|^3 under linear interpolation from u to v.
    if u == v:
        return abs(u)**3
    return (v*abs(v)**3-u*abs(u)**3)/(4*(v-u))


def check_integrals():
    cases = 0
    sign_changes = 0
    for D in ((1,), (1,3,7), (1,2,3,4,8), (2,6,10,14), (3,5,9,15,25)):
        for h in map(Q, ('1/2','2/5','1/4','1/9','1/113','1/1024')):
            knots = {Q(0), Q(1)}
            for d in D:
                for j,c,b in product(range(d),(0,Q(1,2)),(-h,0,h)):
                    knots.add((Q(j+c+b)/d)%1)
            knots = sorted(knots)
            vals = [H(D,t,h) for t in knots]
            energy = cubic = Q(0)
            for a,b,u,v in zip(knots,knots[1:],vals,vals[1:]):
                assert H(D,(a+b)/2,h) == (u+v)/2
                energy += (b-a)*(u*u+u*v+v*v)/3
                cubic += (b-a)*abs_cube(u,v)
                sign_changes += u*v < 0
            assert energy <= len(D)
            assert cubic <= (33000 if all(d%2 for d in D) else 100000)*h*len(D)**2
            if D == (1,) and h <= Q(1,4):
                assert cubic == h and energy == 4*h/3
            cases += 1
    assert sign_changes > 0
    print("Piecewise exact integrals:", cases, "interior sign changes:", sign_changes)


def lift(D,b,P,h):
    def A(t,v):
        return sum(dist(d*t) <= v for d in D)
    return sum(A((b+j)/P,2*h) for j in range(P)), A(b,2*P*h)


def check_lifts():
    cases = boundary = 0
    for P in (1,2,4,8,16,32):
        D = (1,3,5,11,15)
        for h in (Q(1,64*P),Q(1,32*P),Q(1,5*P)):
            angles = {Q(j,41) for j in range(41)}
            for d in D:
                for i in range(d):
                    for sign in (-1,1):
                        b = (i+sign*2*P*h)/d % 1
                        assert dist(b*d) == 2*P*h
                        angles.add(b)
                        boundary += 1
            for b in angles:
                x,y = lift(D,b,P,h)
                assert x == y
                cases += 1
    assert lift((2,),Q(0),2,Q(1,128)) == (2,1)
    assert lift((1,),Q(1,2),2,Q(1,8)) == (2,1)
    print("Lift identities:",cases,"endpoint constructions:",boundary,"controls: 2")


def count_triples(D,K):
    R = Counter(j*d for d in D for j in range(-K,K+1) if j)
    return sum(x*y*R[a-b] for a,x in R.items() for b,y in R.items())


def check_triples():
    cases = 0
    for m in range(1,9):
        for D,K in product(combinations(range(1,9),m), range(1,6)):
            t = count_triples(D,K)
            assert t <= 16000000*m*m*K*K
            # Independent enumeration of the last modulus and its signed quotient.
            if m <= 4 and K <= 3:
                entries = [d*k for d in D for k in range(-K,K+1) if k]
                assert t == sum(1 for a,b,d in product(entries,entries,D)
                                if a != b and (a-b)%d==0 and abs(a-b)<=K*d)
            cases += 1
    for K in (1,2,8,32):
        assert count_triples((7,),K) == 3*K*(K-1)
    assert count_triples((2,3,6),6) > count_triples((1,),6)
    print("All nonempty subsets of 1 through 8, multipliers 1 through 5:",cases)


def check_residues():
    cases = 0
    for R in range(3,11):
        band = range(R//2+1,R+1)
        for size in range(1,len(band)+1):
            for D,L in product(combinations(band,size), (2,4,6)):
                rho = Counter({t:sum(t%d==0 for d in D)
                               for t in range(1-L*R,L*R) if t})
                nu = {d:Counter() for d in D}
                for d in D:
                    for t,w in rho.items():
                        nu[d][t%d] += w
                energy = sum(z**2 for row in nu.values() for z in row.values())
                diag = size*sum(z**2 for z in rho.values())
                off = sum(x*y*sum((a-b)%d==0 for d in D)
                          for a,x in rho.items() for b,y in rho.items() if a!=b)
                assert energy == diag+off
                assert diag <= 16*size**2*L**2 and off <= count_triples(D,4*L)
                for start in (-719,0,373):
                    inc = Counter(start+(-start)%d+j*d for d in D for j in range(L))
                    for threshold in (1,2):
                        V = [x for x in inc if inc[x] >= threshold]
                        r = Counter(x-y for x in V for y in V)
                        m = {d:Counter(x%d for x in V) for d in D}
                        E = sum(x*x for row in m.values() for x in row.values())
                        assert E == size*len(V)+sum(v*r[t] for t,v in rho.items())
                        cross = sum(m[d][-c%d]*v for d in D for c,v in nu[d].items())
                        assert threshold*(E-size*len(V)) <= cross
                        assert cross**2 <= E*energy
                        cases += 1
    print("Residue transfers, including shifts and empty rich sets:",cases)


def check_remainders():
    # Exhaust all residue choices for every set of up to three divisors of t.
    cases = incompatible = 0
    for t in range(1,41):
        divisors = [d for d in range(1,t+1) if t%d==0]
        classes = {d:[sum(1<<u for u in range(b,t,d)) for b in range(d)] for d in divisors}
        sizes = Counter(gcd(i,t) for i in range(t))
        for m in (1,2,3):
            for D in combinations(divisors,m):
                lower = sum(sizes[d] for d in D)
                for masks in product(*(classes[d] for d in D)):
                    union,common = 0,(1<<t)-1
                    for mask in masks:
                        union |= mask
                        common &= mask
                    assert bin(union).count('1') >= lower
                    cases += 1
                    incompatible += not common
    assert incompatible
    # The zero-class compression need not hold on incomplete periods.
    assert len({i for i in range(1) if i%3==1}) < len({i for i in range(1) if i%3==0})
    partial = {i for i in range(4) if i%2==0 or i%3==2}
    aligned = {i for i in range(4) if i%2==0 or i%3==0}
    assert partial == {0,2} and aligned == {0,2,3}
    assert all(sum(i%2==0 or i%3==b for i in range(6)) == 4 for b in (0,2))
    print("Complete-period unions:",cases,"incompatible residue systems:",incompatible)
    cases = 0
    for R,L,start in product((5,8,12,16),(65,66,81),(-213,0,239)):
        D = range(R//2+1,R+1)
        for b in ({d:0 for d in D}, {d:(d//2+1)%d for d in D}, {d:2**d%d for d in D}):
            triples = set()
            end = start+L*R
            for d in D:
                for u in range(start+(b[d]-start)%d,end,d):
                    for t in range(d,min(L*R//4,(end-u-1)//2)+1,d):
                        triples.add((u,t))
            assert 40*len(triples) >= len(D)*L**2
            cases += 1
    print("Shifted three-term counts in full windows:",cases)


def check_sharpness():
    for s,m in product((1,5,11,23),(4,16,64,128)):
        D = range(s+1,2*s+1)
        R = Counter(j*d for d in D for j in range(1,m+1))
        diagonal = s*sum(v*v for v in R.values())
        assert diagonal <= 4*s*s*m*sum(Q(1,j) for j in range(1,m+1))
        pairs = 0
        for f in D:
            row = Counter()
            for a,v in R.items():
                row[a%f] += v
            pairs += sum(c*c for c in row.values())
        assert 2*pairs >= s*s*m*m
        if m == 128:
            assert 4*(pairs-diagonal) >= s*s*m*m
    print("Sharpness examples: 16")


def check_constants():
    assert 64+8*256*16 < 33000
    assert 8*33000**2 < 100000**2
    assert Q(63,100)**3 > Q(1,4)
    assert Q(5,4)**3*100000*4/Q(37,100)**3 < 16000000
    assert sum(Q(1,p*p) for p in (2,3,5,7,11,13,17))+Q(1,36) < Q(47,100)
    assert Q(53,200)-Q(1,65) > Q(49,200)
    assert Q(49,200)-Q(1,12) == Q(97,600)
    assert (28*2*Q(97,600)**2)**2 > 2
    assert 16+16*16000000 < 16001**2
    assert 18*16001+1 == 288019 and 28*288019**2 < 13999**3
    assert Q(53,2000)-Q(1,80) > Q(1,80)
    assert (4600*2)**2 > 2*80**4
    assert 80*16001+1 == 1280081 and 4600*1280081**2 < 200000**3
    for n in (65,66,127):
        for a in (-10**32,-10,0,251,10**32):
            good = 0
            for u in range(a,a+n):
                for w in range(a,a+n):
                    if w==u or (w-u)%2:
                        continue
                    k = (w-u)//2
                    if gcd(u,k)==1:
                        assert gcd(u+k,w)==1
                        good += 1
            assert 200*good >= 49*n*n
    print("Constant inequalities and signed primitive-step controls passed.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    check_integrals()
    check_lifts()
    check_triples()
    check_residues()
    check_remainders()
    check_sharpness()
    check_constants()
    print("All exact checks passed.")
