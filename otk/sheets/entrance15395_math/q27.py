"""ข้อ 27 — Multiples of 8 add to 26·300 = 7800 and multiples of 24 to 8·300 = 2400.

``check`` adds the numbers."""
PARAMS = {'top': 400}
ANSWER = 5400
VARIANTS = [{'top': 300}]


def solve(top=400):
    def total(d):
        a, b = -(-200 // d), top // d
        return d * (a + b) * (b - a + 1) // 2
    return total(8) - total(24)


def check(top=400):
    return sum(n for n in range(200, top + 1) if n % 8 == 0 and n % 12)
