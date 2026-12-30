"""ข้อ 13 — n^(n^n) = n^(n·n) for n = 1 or n^n = n², that is n = 2: two numbers.

``check`` compares the powers modulo a large prime; add changes the exponent n · n to n · n + add."""
PARAMS = {'add': 0}
ANSWER = 2
VARIANTS = [{'add': 18}, {'add': 1}]


def solve(add=0):
    # for n > 1 the exponents n^n and n² + add must be equal
    return 1 + sum(n ** n == n * n + add for n in range(2, 12))


def check(add=0):
    p = 10 ** 18 + 9
    return sum(pow(n, n ** n, p) == pow(n, n * n + add, p) for n in range(1, 30))

