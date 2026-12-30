"""ข้อ 30 — The two who got on at B leave at C or not.

``check`` follows every passenger; b is the number who get on at B."""
PARAMS = {'b': 2}
ANSWER = 20
VARIANTS = [{'b': 1}]


def solve(b=2):
    low, high = max(0, 3 - (9 - 5)), min(b, 3)
    return (high - low) * (130 - 120)


def check(b=2):
    fares = set()
    for k in range(b + 1):
        # k of those from B and 3 − k of those from A leave at C
        if 0 <= 3 - k <= 4:
            riders = [1] * 5 + [1] * k + [2] * (3 - k) + [2] * (b - k) + [3] * (4 - (3 - k)) + [1] * 4
            fares.add(sum(120 if s == 1 else 130 for s in riders))
    return max(fares) - min(fares)
