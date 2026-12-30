"""ข้อ 2 — 729 = 3⁶ is a whole power of 3, 9, 27 and 729: 4 numbers.

``check`` multiplies every base up; e is the exponent 6."""
PARAMS = {'e': 6}
ANSWER = 4
VARIANTS = [{'e': 5}]


def solve(e=6):
    return sum(e % d == 0 for d in range(1, e + 1) if 3 ** d <= 2021)


def check(e=6):
    count = 0
    for b in range(2, 2022):
        p = b
        while p < 3 ** e:
            p *= b
        count += p == 3 ** e
    return count
