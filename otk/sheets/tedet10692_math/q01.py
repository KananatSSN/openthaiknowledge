"""ข้อ 1 — Every side has the sum −6, so B = 8 and A = 3.

``check`` tries whole A and B; r is the number 8 on the right side."""
PARAMS = {'r': 8}
ANSWER = 3
VARIANTS = [{'r': 10}]


def solve(r=8):
    s = -4 + 6 - 1 - 7
    B = s - (-4 + r - 18)
    return s - (-7 - 10 + B)


def check(r=8):
    out = [a for a in range(-60, 61) for b in range(-60, 61) if -4 + 6 - 1 - 7 == -4 + r - 18 + b == -7 + a - 10 + b]
    return out[0] if len(out) == 1 else None

