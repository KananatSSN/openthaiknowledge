"""ข้อ 29 — the only 4-digit number with different digits that fits all four answers is 3870 (option 1).

Each clue is (guess, digits in common, digits in the right place). The answer is the only number, without a leading zero, that fits all clues, else None. ``solve`` scores digit permutations; ``check`` runs through 1000–9999."""

PARAMS = {'clues': [('4607', 2, 0), ('1385', 2, 0), ('2879', 2, 2), ('5461', 0, 0)]}
ANSWER = "3870"
VARIANTS = [{'clues': [('4607', 2, 0), ('1385', 1, 1), ('2879', 2, 2), ('5461', 0, 0)]}, {'clues': [('4607', 3, 2), ('1385', 1, 1), ('2879', 0, 0), ('5461', 3, 0)]}, {'clues': [('4607', 2, 0), ('1385', 2, 2), ('2879', 1, 0), ('5461', 3, 0)]}]


def solve(clues=[('4607', 2, 0), ('1385', 2, 0), ('2879', 2, 2), ('5461', 0, 0)]):
    from itertools import permutations
    hits = []
    for p in permutations("0123456789", 4):
        if p[0] == "0":
            continue
        s = "".join(p)
        if all(len(set(g) & set(s)) == c and sum(a == b for a, b in zip(g, s)) == r for g, c, r in clues):
            hits.append(s)
    return hits[0] if len(hits) == 1 else None


def check(clues=[('4607', 2, 0), ('1385', 2, 0), ('2879', 2, 2), ('5461', 0, 0)]):
    hits = []
    for n in range(1000, 10000):
        s = str(n)
        if len(set(s)) < 4:
            continue
        ok = True
        for g, c, r in clues:
            common = sum(1 for ch in g if ch in s)
            right = sum(1 for i in range(4) if g[i] == s[i])
            if (common, right) != (c, r):
                ok = False
                break
        if ok:
            hits.append(s)
    return hits[0] if len(hits) == 1 else None
