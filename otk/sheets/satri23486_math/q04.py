"""ข้อ 4 — the pairs next meet after 12, 20 and 30 days, so all three meet every ค.ร.น.(12, 20, 30) = 60 days: days 0, 60, …, 360 of
2568, 7 times.

The answer is the number of joint visits in the year. ``check`` tries every x, y, z with those pairwise meetings."""

PARAMS = {'pairs': (12, 20, 30), 'days': 365}
ANSWER = 7
VARIANTS = [{'pairs': (12, 18, 36)}, {'days': 366}, {'pairs': (6, 10, 15)}]


def solve(pairs=(12, 20, 30), days=365):
    import math
    L = math.lcm(*pairs)
    return (days - 1) // L + 1


def check(pairs=(12, 20, 30), days=365):
    import math
    out = set()
    for x in range(1, max(pairs) + 1):
        for y in range(1, max(pairs) + 1):
            if math.lcm(x, y) != pairs[0]:
                continue
            for z in range(1, max(pairs) + 1):
                if math.lcm(x, z) == pairs[1] and math.lcm(y, z) == pairs[2]:
                    L = math.lcm(x, y, z)
                    out.add(sum(1 for d in range(days) if d % L == 0))
    return out.pop() if len(out) == 1 else tuple(sorted(out))
