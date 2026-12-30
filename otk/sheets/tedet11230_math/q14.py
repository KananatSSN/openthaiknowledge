"""ข้อ 14 — Each side has the sum −4: B = −4 and A = −3.

``check`` tries whole A and B; m is the 2 of the lower side."""
PARAMS = {'m': 2}
ANSWER = 12
VARIANTS = [{'m': 4}]


def solve(m=2):
    s = 3 - 5 - 2
    B = s + 2 - m
    A = s - 3 - B
    return A * B


def check(m=2):
    out = [a * b for a in range(-20, 21) for b in range(-20, 21) if 3 + a + b == 3 - 5 - 2 == b + m - 2]
    return out[0] if len(out) == 1 else None

