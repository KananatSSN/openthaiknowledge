"""ข้อ 28 — (a − 1)(b − 1) = 289 with a ≠ b gives 2 and 290, and (a − 1)(b − 1)(c − 1) = 2023 gives c = 8: 580 + 8 = 588.

``check`` searches the numbers; r is the 2024."""
PARAMS = {'r': 2024}
ANSWER = 588
VARIANTS = [{'r': 2891}]


def solve(r=2024):
    return 2 * 290 + (r - 1) // 289 + 1


def check(r=2024):
    found = set()
    for a in range(2, 400):
        for b in range(a + 1, 400):
            if a * b - a - b == 288:
                found |= {a * b + c for c in range(1, 3000) if c not in (a, b) and a * b * c - a * b - b * c - c * a + a + b + c == r}
    assert len(found) == 1
    return found.pop()
