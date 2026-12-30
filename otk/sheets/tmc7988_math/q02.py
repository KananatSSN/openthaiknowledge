"""ข้อ 2 — (a − 1)(a² + a + 1) = a³ − 1 = 10¹² − 1: twelve digits 9.

``check`` multiplies; e is the number of zeros of a."""
PARAMS = {'e': 4}
ANSWER = 12
VARIANTS = [{'e': 3}]


def solve(e=4):
    return 3 * e


def check(e=4):
    a = 10 ** e
    return str((a - 1) * (a * a + a + 1)).count('9')

