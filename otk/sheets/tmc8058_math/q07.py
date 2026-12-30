"""ข้อ 7 — 1/z = (3 − 4i)/25 + (7 − i)/50 = (13 − 9i)/50, so |z|² = 2500/250 = 10.

``check`` uses complex division; m is the real part 7."""
PARAMS = {'m': 7}
ANSWER = 10
VARIANTS = [{'m': 2}]


def solve(m=7):
    # z = pq/(p + q)
    return 25 * (m * m + 1) / ((3 + m) ** 2 + 25)


def check(m=7):
    z = 1 / (1 / complex(3, 4) + 1 / complex(m, 1))
    return round(z.real ** 2 + z.imag ** 2, 9)
