"""ข้อ 23 — Only a heavy B makes both left pans go down.

``check`` tests every weight, lighter and heavier; pans lists the lower and the upper pan of each weighing."""
PARAMS = {'pans': (('AB', 'CD'), ('BC', 'EF'))}
ANSWER = 'B'
VARIANTS = [{'pans': (('AC', 'BD'), ('BC', 'EF'))}]


def solve(pans=(('AB', 'CD'), ('BC', 'EF'))):
    heavy = set('ABCDEF')
    light = set('ABCDEF')
    for low, high in pans:
        heavy &= set(low)
        light &= set(high)
    out = heavy | light
    return out.pop() if len(out) == 1 else None


def check(pans=(('AB', 'CD'), ('BC', 'EF'))):
    out = []
    for p in 'ABCDEF':
        for w in (0.5, 1.5):
            g = {x: 1.0 for x in 'ABCDEF'}
            g[p] = w
            if all(sum(g[x] for x in low) > sum(g[x] for x in high) for low, high in pans):
                out.append(p)
    return out[0] if len(out) == 1 else None

