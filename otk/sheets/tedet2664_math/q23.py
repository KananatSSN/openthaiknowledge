"""ข้อ 23 — 205 is nearer than 194.

``check`` compares the distances; s is the 82."""
PARAMS = {'s': 82}
ANSWER = 55
VARIANTS = [{'s': 92}]


def solve(s=82):
    return min(range(11, 100, 11), key=lambda v: abs(s + 68 + v - 200))


def check(s=82):
    low = max(v for v in range(0, 100, 11) if s + 68 + v <= 200)
    high = low + 11
    return high if s + 68 + high - 200 < 200 - (s + 68 + low) else low

