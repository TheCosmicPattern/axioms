"""Exact regressions for the conditions retained in Face IV."""
from fractions import Fraction as F
from itertools import product


def add(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(c, a):
    return [[c*x for x in r] for r in a]


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def sub(a, b):
    return add(a, scale(-1, b))


def jordan(n):
    return [[F(j == i+1) for j in range(n)] for i in range(n)]


def nilpotent_sylvester(a, b, delta, c):
    """Solve delta*X + A*X - X*B = C for nilpotent Jordan A,B."""
    x = [[F(0) for _ in row] for row in c]
    term = c
    for k in range(len(a)+len(b)-1):
        x = add(x, scale(F(1, delta**(k+1)), term))
        term = sub(mul(term, b), mul(a, term))
    return x


def spectral_check():
    for m, n, delta in product(range(1, 5), range(1, 5), (-3, -1, 1, 3)):
        a, b = jordan(m), jordan(n)
        for i, j in product(range(m), range(n)):
            c = [[F((u,v)==(i,j)) for v in range(n)] for u in range(m)]
            x = nilpotent_sylvester(a, b, delta, c)
            if add(scale(delta, x), sub(mul(a,x), mul(x,b))) != c:
                return False
    # Independent moving-family derivative, S(t)=I+t E31, S(t)^-1=I-t E31.
    t = [[0,1,0],[0,0,0],[0,0,1]]
    p = [[1,0,0],[0,1,0],[0,0,0]]
    q = [[0,0,0],[0,0,0],[0,0,1]]
    k = [[0,0,0],[0,0,0],[1,0,0]]
    dt, dp = sub(mul(k,t),mul(t,k)), sub(mul(k,p),mul(p,k))
    naive = scale(-1, add(mul(mul(q,dt),p),mul(mul(p,dt),q)))
    # The static eigenspaces at zero do not supply the derivative.
    # Reconstruct it from the gap and the two blocks, without the generator k.
    x = nilpotent_sylvester(jordan(1), scale(-1,jordan(2)), -1, [dt[2][:2]])
    return (naive != dp and x == [dp[2][:2]]
            and sub(mul(t,dp),mul(dp,t)) == sub(mul(p,dt),mul(dt,p)))


def confluence_check():
    edges = {'a': {'b','c'}, 'b': {'a','d'}, 'c': {'a','e'}, 'd': set(), 'e': set()}
    reach = {v: {v} for v in edges}
    for _ in edges:
        reach = {v: reach[v] | set().union(*(reach[w] for w in edges[v])) for v in edges}
    local = all(reach[u] & reach[v] for out in edges.values() for u,v in product(out,repeat=2))
    global_join = all(reach[u] & reach[v] for out in reach.values() for u,v in product(out,repeat=2))
    return local and not global_join and reach['d'] == {'d'} and reach['e'] == {'e'}


def feedback_check():
    vectors = list(product(range(2), repeat=2))
    def apply(a, x):
        return tuple(sum(u*v for u,v in zip(r,x)) % 2 for r in a)
    for entries in product(range(2), repeat=4):
        a = (entries[:2],entries[2:])
        kernel = [x for x in vectors if apply(a,x)==(0,0)]
        left = [u for u in vectors if apply(tuple(zip(*a)),u)==(0,0)]
        for b, rhs in product(vectors, repeat=2):
            solutions = [x for x in vectors if apply(a,x)==rhs]
            outputs = {apply((b,),x) for x in solutions}
            # Check existence independently of the enumerated solutions.
            feasible = all(apply((u,),rhs)==(0,) for u in left)
            condition = feasible and all(apply((b,),x)==(0,) for x in kernel)
            if feasible != bool(solutions):
                return False
            if (len(outputs)==1) != condition:
                return False
    return True


if __name__ == '__main__':
    for check in (spectral_check, confluence_check, feedback_check):
        if not check():
            raise RuntimeError(check.__name__)
        print(check.__name__, 'passed')
