"""ข้อ 3 — a = ห.ร.ม.(72, 128) = 8 and b = ค.ร.น.(42, 8) = 168: b − a = 160.

The answer is b − a. ``check`` tries candidates."""

PARAMS = {'x': 72, 'y': 128, 'z': 42}
ANSWER = 160
VARIANTS = [{'z': 30}, {'y': 96}, {'x': 60, 'y': 84, 'z': 35}]


def solve(x=72, y=128, z=42):
    import math
    a = math.gcd(x, y)
    return math.lcm(z, a) - a


def check(x=72, y=128, z=42):
    a = max(d for d in range(1, min(x, y) + 1) if x % d == 0 and y % d == 0)
    b = next(m for m in range(1, 10 ** 6) if m % z == 0 and m % a == 0)
    return b - a
