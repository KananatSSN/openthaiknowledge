"""ข้อ 34 — Of the 25 + 40 = 65 who smoke more than 20, 40 have no cancer: 8/13. (The key's 2/15 is 40/300.)

``check`` lists the 300 smokers and keeps the group asked about."""
PARAMS = {'col': 2}                             # 0–4, 5–20, more than 20
ANSWER = 8 / 13
VARIANTS = [{'col': 1}, {'col': 0}]
_ILL, _WELL = (8, 7, 25), (150, 70, 40)


def solve(col=2):
    return _WELL[col] / (_ILL[col] + _WELL[col])


def check(col=2):
    people = [(c, True) for c in range(3) for _ in range(_ILL[c])] + [(c, False) for c in range(3) for _ in range(_WELL[c])]
    group = [ill for c, ill in people if c == col]
    return group.count(False) / len(group) if len(people) == 300 else None
