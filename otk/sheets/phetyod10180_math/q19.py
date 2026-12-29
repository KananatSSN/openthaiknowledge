"""ข้อ 19 — Boys who play football: 25 − 9 = 16; girls in basketball: 5, so 4 boys are: 16 − 4 = 12.

``check`` tries every split of the basketball players (the same question as item 41 of the 2547 paper)."""
PARAMS = {'basket': 9}
ANSWER = 12
VARIANTS = [{'basket': 8}]


def solve(basket=9):
    return (45 - 20 - 9) - (basket - (20 - 15))


def check(basket=9):
    hits = [bf - bb for bf in range(26) for bb in range(basket + 1)
            if 25 - bf == 9 and 20 - (basket - bb) == 15 and bb <= bf and basket - bb <= 23 - bf]
    assert len(hits) == 1
    return hits[0]
