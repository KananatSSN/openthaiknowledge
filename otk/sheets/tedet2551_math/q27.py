"""ข้อ 27 — Each of the 6 places has a 1 in half of 64 numbers.

``check`` writes the numbers; n is the last number 63."""
PARAMS = {'n': 63}
ANSWER = 192
VARIANTS = [{'n': 127}]


def solve(n=63):
    k = n.bit_length()
    return k * 2 ** (k - 1)


def check(n=63):
    total = 0
    for m in range(1, n + 1):
        while m:
            total += m % 2
            m //= 2
    return total

