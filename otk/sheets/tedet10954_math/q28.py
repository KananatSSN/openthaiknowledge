"""ข้อ 28 — Home, A, E, C, D, B, home; w lists the fares, H being home.

``check`` searches over the place and the towns seen, so a town may be passed twice."""
from itertools import permutations, product

PARAMS = {'w': {'HA': 60, 'HB': 40, 'HC': 30, 'AB': 90, 'AE': 70, 'EC': 40, 'CD': 20, 'DE': 50, 'BD': 50}}
ANSWER = 280
VARIANTS = [{'w': {'HA': 80, 'HB': 40, 'HC': 30, 'AB': 90, 'AE': 70, 'EC': 40, 'CD': 20, 'DE': 50, 'BD': 50}}]


def solve(w={'HA': 60, 'HB': 40, 'HC': 30, 'AB': 90, 'AE': 70, 'EC': 40, 'CD': 20, 'DE': 50, 'BD': 50}):
    g = {(a, b): min(w.get(a + b, 9999), w.get(b + a, 9999)) for a in 'HABCDE' for b in 'HABCDE'}
    for k, a, b in product('HABCDE', repeat=3):
        g[a, b] = min(g[a, b], g[a, k] + g[k, b])
    return min(sum(g[x, y] for x, y in zip(('H',) + p, p + ('H',))) for p in permutations('ABCDE'))


def check(w={'HA': 60, 'HB': 40, 'HC': 30, 'AB': 90, 'AE': 70, 'EC': 40, 'CD': 20, 'DE': 50, 'BD': 50}):
    best = {('H', ''): 0}
    more = True
    while more:
        more = False
        for (at, seen), c in list(best.items()):
            for road, fare in w.items():
                if at in road:
                    to = road.replace(at, '')
                    now = ''.join(sorted(set(seen) | {to} - {'H'}))
                    if c + fare < best.get((to, now), 9999):
                        best[to, now] = c + fare
                        more = True
    return best['H', 'ABCDE']

