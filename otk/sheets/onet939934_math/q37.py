"""ข้อ 37 — a₃ = 23, a₂ = 21, a₁ = 20.

``check`` tries the first term."""
PARAMS = {'a4': 26}
ANSWER = 64
VARIANTS = [{'a4': 10}]


def solve(a4=26):
    return (a4 - 3) + (a4 - 5) + (a4 - 6)


def check(a4=26):
    for first in range(-100, 100):
        s = [first]
        for n in (1, 2, 3):
            s.append(s[-1] + n)
        if s[3] == a4:
            return sum(s[:3])
