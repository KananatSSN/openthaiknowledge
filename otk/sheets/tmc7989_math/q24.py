"""ข้อ 24 — The numbers of girls multiply to 0.51 · 400 = 204 = 12 · 17, so the boys give 8 · 3/400 = 0.06.

``check`` tries all numbers of girls; p is the 0.51 in hundredths."""
PARAMS = {'p': 51}
ANSWER = 0.06
TOL = 1e-9
VARIANTS = [{'p': 57}]


def solve(p=51):
    n = 4 * p
    a = next(a for a in range(20, 0, -1) if n % a == 0 and n // a <= 20)
    return (20 - a) * (20 - n // a) / 400


def check(p=51):
    found = {(400 - 20 * (a + b) + a * b) / 400 for a in range(21) for b in range(21) if 100 * a * b == 400 * p}
    return found.pop() if len(found) == 1 else None

