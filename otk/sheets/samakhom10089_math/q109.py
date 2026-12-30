"""ข้อ 109 — Readers of two or three papers: 8 + 5 + 4 − 2 · 2 = 13%, so at most one: 0.87.

``check`` builds 100 people region by region; t is the percentage that reads all three."""
PARAMS = {'t': 2}
ANSWER = 0.87
VARIANTS = [{'t': 3}]


def solve(t=2):
    return 1 - (8 + 5 + 4 - 2 * t) / 100


def check(t=2):
    regions = {'ABC': t, 'AB': 8 - t, 'AC': 5 - t, 'BC': 4 - t}
    for one, size in (('A', 20), ('B', 16), ('C', 14)):
        regions[one] = size - sum(v for k, v in regions.items() if one in k)
    regions[''] = 100 - sum(regions.values())
    assert min(regions.values()) >= 0
    return sum(v for k, v in regions.items() if len(k) <= 1) / 100
