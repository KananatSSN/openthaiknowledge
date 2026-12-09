"""ข้อ 7 — girls g ≥ 11 and 2g + 15 ≤ 100, so g = 11, …, 42: 32 possible numbers of boys.

The answer is the count. ``check`` tries every class."""

PARAMS = {'cap': 100, 'gmin': 10, 'gap': 15}
ANSWER = 32
VARIANTS = [{'cap': 80}, {'gmin': 20}, {'gap': 5}]


def solve(cap=100, gmin=10, gap=15):
    return max(0, (cap - gap) // 2 - gmin)


def check(cap=100, gmin=10, gap=15):
    return len({b for g in range(gmin + 1, cap + 1) for b in [g + gap] if g + b <= cap})
