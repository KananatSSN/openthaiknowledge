"""ข้อ 13 — Every positive number is some aⁿ, so 1 is closed; in 3, −x·(−1) = x. 0·√2 = 0 breaks 2, and y(x − y) is not x(y − x).

``check`` tests samples, writing the irrational numbers as multiples of √2."""
PARAMS = {'s': -1}                              # x ∗ y = s·xy
ANSWER = '(1), (3)'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '(1), (3)' if s == -1 else '(1)'


def check(s=-1):
    one = all(a ** n * b ** m > 0 for a in (0.5, 2, 3) for b in (0.2, 5) for n in range(-3, 4) for m in range(-3, 4))    # any p > 0 is p¹
    two = all(a * k != 0 for a in range(-3, 4) for k in (1, 2, -5))     # a·k√2 is irrational when a·k ≠ 0
    Z = range(-9, 0)
    three = all(s * x * y < 0 for x in Z for y in Z) and all(s * x * -1 == x for x in Z)
    four = all(y * (x - y) == x * (y - x) for x in range(-3, 4) for y in range(-3, 4))
    return ', '.join(f'({i})' for i, v in enumerate((one, two, three, four), 1) if v)
