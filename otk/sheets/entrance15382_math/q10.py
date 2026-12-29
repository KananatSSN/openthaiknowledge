"""ข้อ 10 — 100 − (60 + 55 − 40).

``check`` shares out 100 viewers."""
PARAMS = {'a': 60, 'b': 55, 'both': 40}
ANSWER = 25
VARIANTS = [{'both': 35}, {'a': 50}]


def solve(a=60, b=55, both=40):
    return 100 - (a + b - both)


def check(a=60, b=55, both=40):
    likes = [(i < a, a - both <= i < a - both + b) for i in range(100)]
    assert sum(p and q for p, q in likes) == both
    return sum(not p and not q for p, q in likes)
