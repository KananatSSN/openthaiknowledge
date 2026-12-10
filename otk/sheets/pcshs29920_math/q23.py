"""ข้อ 3.3 — searching every mix of normal-price sets and special triples within 520 baht, with at least one C or D set and at least
one normal-price set, the most pieces is 115.

The answer is the most pieces. Sets are (pieces, normal price, special price for 3 or None). ``solve`` runs a knapsack over prices;
``check`` loops over counts."""

PARAMS = {'budget': 520, 'sets': ((1, 7, None), (3, 18, 50), (6, 30, 85), (9, 42, 120))}
ANSWER = 115
VARIANTS = [{'budget': 300}, {'budget': 1000}, {'sets': ((1, 7, None), (3, 18, 50), (6, 30, 80), (9, 42, 120))}]


def solve(budget=520, sets=((1, 7, None), (3, 18, 50), (6, 30, 85), (9, 42, 120))):
    # state: (money spent) -> best pieces for flags (has C/D, has normal)
    NEG = -1
    best = [[[NEG] * 2 for _ in range(2)] for _ in range(budget + 1)]
    best[0][0][0] = 0
    items = []
    for k, (pc, p, sp) in enumerate(sets):
        cd = k >= 2
        items.append((p, pc, cd, True))
        if sp is not None:
            items.append((sp, 3 * pc, cd, False))
    for m in range(budget + 1):
        for f1 in range(2):
            for f2 in range(2):
                v = best[m][f1][f2]
                if v < 0:
                    continue
                for price, pc, cd, normal in items:
                    if m + price <= budget:
                        g1, g2 = f1 | cd, f2 | normal
                        best[m + price][g1][g2] = max(best[m + price][g1][g2], v + pc)
    return max(best[m][1][1] for m in range(budget + 1))


def check(budget=520, sets=((1, 7, None), (3, 18, 50), (6, 30, 85), (9, 42, 120))):
    from itertools import product
    best = -1
    opts = []
    for k, (pc, p, sp) in enumerate(sets):
        opts.append((p, pc, k >= 2, True))
        if sp is not None:
            opts.append((sp, 3 * pc, k >= 2, False))
    def rec(i, money, pieces, cd, normal):
        nonlocal best
        if i == len(opts):
            if cd and normal:
                best = max(best, pieces)
            return
        price, pc, c, nm = opts[i]
        for n in range(0, (budget - money) // price + 1):
            rec(i + 1, money + n * price, pieces + n * pc, cd or (c and n > 0), normal or (nm and n > 0))
    rec(0, 0, 0, False, False)
    del product
    return best
