"""ข้อ 23 — The boys weigh 1400 kg; 1400/n < 70 needs n > 20, so at least 21.

``check`` goes up from 1; m is the 70."""
PARAMS = {'m': 70}
ANSWER = 21
VARIANTS = [{'m': 60}]


def solve(m=70):
    return 1400 // m + 1


def check(m=70):
    boys, n = 1050 // 3 * 4, 1
    while boys / n >= m:
        n += 1
    return n

