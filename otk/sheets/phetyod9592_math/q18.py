"""ข้อ 18 — 1 + 5 + 7 + 11 + 13 + 17 + 19 + 23 + 25 = 121 balls out of 325.

``solve`` uses inclusion–exclusion; ``check`` fills the box."""
PARAMS = {'n': 25}
ANSWER = 121 / 325
VARIANTS = [{'n': 20}]


def solve(n=25):
    def multiples(d):
        k = n // d
        return d * k * (k + 1) // 2
    return (multiples(1) - multiples(2) - multiples(3) + multiples(6)) / multiples(1)


def check(n=25):
    box = [i for i in range(1, n + 1) for _ in range(i)]
    return sum(i % 2 != 0 and i % 3 != 0 for i in box) / len(box)
