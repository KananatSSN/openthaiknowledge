"""ข้อ 21 — x³ − x is divisible by 6, so the sum leaves the same remainder as 2023: always 1.

``check`` tests the rule and many sums; s is the 2023."""
PARAMS = {'s': 2023}
ANSWER = 1
VARIANTS = [{'s': 2025}]


def solve(s=2023):
    return s % 6


def check(s=2023):
    values = set()
    for start in range(1, 60):
        x = [start + k for k in range(19)]
        last = s - sum(x)
        if last > 0 and last not in x:
            values.add(sum(v ** 3 for v in (*x, last)) % 6)
    for step in range(1, 9):
        x = [1 + step * k for k in range(19)]
        last = s - sum(x)
        if last > 0 and last not in x:
            values.add(sum(v ** 3 for v in (*x, last)) % 6)
    assert all((v ** 3 - v) % 6 == 0 for v in range(6))
    return sum(values)

