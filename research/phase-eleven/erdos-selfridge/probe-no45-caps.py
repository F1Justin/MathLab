"""Evaluate exact head bounds with lower initial conditional-density caps."""
from fractions import Fraction as F
from inspect import getsource

import verify_mixed_fifteen as base

def restart():
    start = getsource(base.backwards)
    start = start.replace("def backwards(parameters, terminal):", "def restart(parameters,data):")
    start = start[:start.index("    threshold =")] + """    grid, table, cubic, linear, constant = data
    places = {(x,d): location(grid, x*d) for x in grid for d in range(2,17)}
""" + start[start.index("    for p, cap in reversed"): ]
    context = vars(base).copy()
    exec(start,context)
    return context['restart']

def main():
    primes = list(base.odd_primes_through(10**7))
    terminal = base.distant_cubic(primes)
    print('terminal',terminal,flush=True)
    caps = base.caps(primes)
    prefix = {p:c for p,c in caps.items() if p<=47}
    later = {p:c for p,c in caps.items() if p>47}
    post = base.backwards(later,terminal)
    head = restart()
    def scores(ps):
        pre = {p:ps.get(p,c) for p,c in prefix.items()}
        data = head(pre,post)
        value = base.score(data,base.law(3,F(2)),base.law(5,F(0)))
        return base.ceil_fraction(value*10**9)
    print("original",scores({}),flush=True)
    for p,c in prefix.items():
        t = (p-1)*(1-1/c)
        for k in range(max(0,int(t)-2),int(t)+3):
            if k==t: continue
            c1 = F(p-1,p-1-k)
            print("candidate",p,k,c1,scores({p:c1}),flush=True)
    ps = {7:F(6,5)}
    best = scores(ps)
    for iteration in range(4):
        for p in prefix:
            c = ps.get(p,prefix[p])
            t = (p-1)*(1-1/c)
            for k in range(max(0,int(t)-2),min((p-1)//2,int(t)+3)):
                if k==t: continue
                c1 = F(p-1,p-1-k)
                score = scores({**ps,p:c1})
                if score < best:
                    ps[p] = c1
                    best = score
                    print("new best",best,ps,flush=True)
        print("round",iteration,best,ps,flush=True)
if __name__=="__main__":
    main()
