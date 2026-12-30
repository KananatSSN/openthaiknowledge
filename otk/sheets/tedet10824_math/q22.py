"""ข้อ 22 — 5 + 3 · 10 + 3.

``check`` multiplies out and halves; g is the 32 gigabytes."""
PARAMS = {'g': 32}
ANSWER = 38
VARIANTS = [{'g': 128}]


def solve(g=32):
    return g.bit_length() - 1 + 30 + 3


def check(g=32):
    bits = g * 1024 * 1024 * 1024 * 8
    n = 0
    while bits > 1:
        bits //= 2
        n += 1
    return n

