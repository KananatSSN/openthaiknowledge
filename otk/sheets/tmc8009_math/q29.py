"""ข้อ 29 — aₖ ≥ k − 2: from k = 8 down to k = 2 there are always 3 digits left to choose from, then 2 and 1: 3⁷ · 2 = 4374.

``check`` counts step by step over the sets of used digits; top is the 8."""
PARAMS = {'top': 8}
ANSWER = 4374
VARIANTS = [{'top': 5}]


def solve(top=8):
    return 3 ** (top - 1) * 2


def check(top=8):
    ways = {0: 1}
    for k in range(top + 1):                                # from the units digit upwards
        new = {}
        for used, n in ways.items():
            for d in range(max(0, k - 2), top + 1):
                if not used >> d & 1:
                    new[used | 1 << d] = new.get(used | 1 << d, 0) + n
        ways = new
    return sum(ways.values())

