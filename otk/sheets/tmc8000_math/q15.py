"""ข้อ 15 — With u = x² − 8x: (u + 12)(u + 15) has the least value −9/4, so k > 9/4: k = 3.

``check`` tabulates the function; a is the 5 and 8 − a the 3."""
PARAMS = {'a': 5}
ANSWER = 3
VARIANTS = [{'a': 4}]


def solve(a=5):
    # the least value is −(12 − a(8 − a))²/4 when it is reached
    return int((a * (8 - a) - 12) ** 2 / 4) + 1


def check(a=5):
    low = min((x - 2) * (x - a) * (x - 6) * (x - (8 - a)) for x in (k / 2000 for k in range(0, 16001)))
    k = 1
    while low + k <= 1e-5:
        k += 1
    return k
