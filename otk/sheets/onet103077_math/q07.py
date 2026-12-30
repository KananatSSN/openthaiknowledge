"""ข้อ 7 — 2 cm to the temple, then 3.2 + 3 = 6.2 cm over the hospital (2.2 + 4.6 = 6.8 over the school): 8.2 · 5 = 41.

``check`` searches the shortest ways in the network; s is the distance from the temple to the school."""
PARAMS = {'s': 2.2}
ANSWER = 41
TOL = 1e-09
VARIANTS = [{'s': 1.2}]


def solve(s=2.2):
    return round(5 * (2 + min(s + 4.6, 6.2)), 9)


def check(s=2.2):
    far = 10 ** 9
    place = ('home', 'temple', 'school', 'hospital', 'market')
    d = {(a, b): 0 if a == b else far for a in place for b in place}
    for a, b, w in (('home', 'temple', 20), ('home', 'school', 26), ('home', 'hospital', 34), ('temple', 'school', round(10 * s)), ('temple', 'hospital', 32), ('school', 'market', 46), ('hospital', 'market', 30)):
        d[a, b] = d[b, a] = w
    for m in place:
        for a in place:
            for b in place:
                d[a, b] = min(d[a, b], d[a, m] + d[m, b])
    return (d['home', 'temple'] + d['temple', 'market']) / 2

