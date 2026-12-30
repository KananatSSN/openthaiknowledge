"""ข้อ 11 — 2ˣ = 512 − 256 − 128.

``check`` tries whole x; c is the 128."""
PARAMS = {'c': 128}
ANSWER = 7
VARIANTS = [{'c': 192}]


def solve(c=128):
    return (512 - 2 ** 8 - c).bit_length() - 1


def check(c=128):
    out = [x for x in range(20) if 512 - 2 ** 8 + 2 ** x == 2 ** (x + 1) + c]
    return out[0] if out else None

