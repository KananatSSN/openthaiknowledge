"""ข้อ 15 — y = x² − 4ax + 6a² = (x − 2a)² + 2a². The answer is the number before a².

``check`` tabulates y for a = 1 and a = −3; c is the 3 in 3a."""
PARAMS = {'c': 3}
ANSWER = 2
VARIANTS = [{'c': 5}]


def solve(c=3):
    # x² − 2(c − 1)ax + (c² − 3)a²
    return c * c - 3 - (c - 1) ** 2


def check(c=3):
    values = set()
    for a in (1, -3):
        low = min((x - a) ** 2 - (x - 2 * a) ** 2 + (x - c * a) ** 2 for x in range(-60, 61))
        values.add(low / a ** 2)
    assert len(values) == 1
    return values.pop()
