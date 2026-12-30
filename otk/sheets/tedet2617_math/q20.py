"""ข้อ 20 — 9 have A, and O and A can give to A.

``check`` asks everybody in the village; t is the 30 people."""
PARAMS = {'t': 30}
ANSWER = 14
VARIANTS = [{'t': 26}]


def solve(t=30):
    return 5 + (t - 5 - 7) // 2


def check(t=30):
    gives = {'O': ('O', 'A', 'B', 'AB'), 'A': ('A', 'AB'), 'B': ('B', 'AB'), 'AB': ('AB',)}
    k = next(v for v in range(t) if 5 + v + 7 + v == t)
    people = ['O'] * 5 + ['A'] * k + ['B'] * 7 + ['AB'] * k
    return sum('A' in gives[p] for p in people)

