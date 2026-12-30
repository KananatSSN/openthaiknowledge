"""ข้อ 28 — With △ = 5 the box is less than 23.

``check`` tries all pairs; b is the 45."""
PARAMS = {'b': 45}
ANSWER = 22
VARIANTS = [{'b': 40}]


def solve(b=45):
    return 73 - 5 - b - 1


def check(b=45):
    return max(s for t in range(5, 10) for s in range(74) if 73 - t - s > b)

