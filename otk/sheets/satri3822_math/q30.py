"""ข้อ 30 — each full 150 bought gives 20 free and each further full 50 gives 5: buying 535 (3 × 150 + 50 + 35) gives 65 free, exactly
600 pencils, for 2675 baht.

The answer is the least cost. ``solve`` counts freebies by formula; ``check`` tries every purchase as a mix of tier blocks and loose
pencils."""

PARAMS = {'need': 600, 'price': 5, 'tiers': ((150, 20), (50, 5))}
ANSWER = 2675
VARIANTS = [{'need': 400}, {'price': 6}, {'need': 1000}]
NOTE = 'Read as 20 free per full 150 and 5 per further full 50; using only the best single tier gives 2900, not a choice.'


def solve(need=600, price=5, tiers=((150, 20), (50, 5))):
    def total(b):
        free, rest = 0, b
        for size, bonus in tiers:
            free += (rest // size) * bonus
            rest %= size
        return b + free
    b = 0
    while total(b) < need:
        b += 1
    return b * price


def check(need=600, price=5, tiers=((150, 20), (50, 5))):
    best = None
    big, small = tiers
    for k in range(0, need // big[0] + 2):
        for m in range(0, big[0] // small[0]):
            base = k * big[0] + m * small[0]
            got = base + k * big[1] + m * small[1]
            loose = max(0, need - got)
            loose = min(loose, small[0] - 1) if got + loose >= need else loose
            if got + loose >= need:
                cost = (base + loose) * price
                best = cost if best is None else min(best, cost)
    return best
