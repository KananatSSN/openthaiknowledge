"""ข้อ 19 — 750 − 311 = 439 baht was spent, the price of the glasses (option 3).

Each option is (item, price). The answer is the item whose price leaves `left` baht. ``check`` tries buying each item."""

PARAMS = {'have': 750, 'left': 311, 'opts': [('กระเป๋า', 349), ('รองเท้า', 229), ('แว่นตา', 439)]}
ANSWER = "แว่นตา"
VARIANTS = [{'left': 401}, {'left': 521}, {'have': 600, 'left': 251}]


def solve(have=750, left=311, opts=[('กระเป๋า', 349), ('รองเท้า', 229), ('แว่นตา', 439)]):
    hits = [name for name, p in opts if p == have - left]
    return hits[0] if len(hits) == 1 else None


def check(have=750, left=311, opts=[('กระเป๋า', 349), ('รองเท้า', 229), ('แว่นตา', 439)]):
    hits = []
    for name, p in opts:
        money = have
        money -= p
        if money == left:
            hits.append(name)
    return hits[0] if len(hits) == 1 else None
