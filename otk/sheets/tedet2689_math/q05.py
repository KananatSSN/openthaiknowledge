"""ข้อ 5 — 80 · 6 = 480, 80 · 7 = 560.

``check`` adds 80 again and again; n is the 555."""
PARAMS = {'n': 555}
ANSWER = 6
VARIANTS = [{'n': 655}]


def solve(n=555):
    return (n - 1) // 80


def check(n=555):
    k = total = 0
    while total + 80 < n:
        total += 80
        k += 1
    return k

