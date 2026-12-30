"""ข้อ 15 — 5.2, 6, 6 and 6.5 cm: the first way. The answer is the option number.

``check`` measures in metres and also searches all ways; w is the distance from the temple to the park."""
PARAMS = {'w': 0.2}
ANSWER = 1
VARIANTS = [{'w': 1.6}]


def solve(w=0.2):
    d = [1 + 0.5 + w + 3.5, 1 + 2 + 3, 1 + 1.5 + 3.5, 1.5 + 2 + 3]
    m = [k for k, v in enumerate(d, 1) if abs(v - min(d)) < 1e-9]
    return m[0] if len(m) == 1 else tuple(m)


def check(w=0.2):
    road = {('home', 'market'): 200, ('market', 'temple'): 100, ('temple', 'park'): round(200 * w), ('park', 'school'): 700, ('home', 'bus'): 200, ('bus', 'park'): 300, ('bus', 'hospital'): 400, ('hospital', 'school'): 600, ('home', 'police'): 300, ('police', 'hospital'): 400}
    ways = (('home', 'market', 'temple', 'park', 'school'), ('home', 'bus', 'hospital', 'school'), ('home', 'bus', 'park', 'school'), ('home', 'police', 'hospital', 'school'))
    long = [sum(road[p] for p in zip(s, s[1:])) for s in ways]
    m = [k for k, v in enumerate(long, 1) if v == min(long)]
    return m[0] if len(m) == 1 else tuple(m)

