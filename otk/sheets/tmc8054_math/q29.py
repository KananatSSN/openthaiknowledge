"""ข้อ 29 — Among 0 to 1023 each of the ten places has 512 ones, and 1024 adds one: 5121.

``check`` counts the ones number by number; e is the 10 of 1024 = 2¹⁰."""
PARAMS = {'e': 10}
ANSWER = 5121
VARIANTS = [{'e': 5}]


def solve(e=10):
    return e * 2 ** (e - 1) + 1


def check(e=10):
    total = 0
    for n in range(1, 2 ** e + 1):
        while n:
            total += n % 2
            n //= 2
    return total

