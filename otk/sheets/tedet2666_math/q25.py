"""ข้อ 25 — The results are 81 to 97.

``check`` computes all sums; n lists the numbers."""
PARAMS = {'n': (70, 75, 80, 81, 84, 87, 89, 90, 92, 96, 98, 99, 100)}
ANSWER = 7
VARIANTS = [{'n': (70, 75, 80, 82, 97, 98, 99, 100)}]


def solve(n=(70, 75, 80, 81, 84, 87, 89, 90, 92, 96, 98, 99, 100)):
    return sum(80 + 0 + 1 <= v <= 80 + 9 + 8 for v in n)


def check(n=(70, 75, 80, 81, 84, 87, 89, 90, 92, 96, 98, 99, 100)):
    made = {int(f'3{a}') + int(f'5{b}') for a in range(10) for b in range(10) if a != b}
    return len(made & set(n))

