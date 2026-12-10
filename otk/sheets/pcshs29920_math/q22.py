"""ข้อ 3.2 — repeated values pin the code: 10 ↔ 05, 28 ↔ 61, 34 ↔ 73, 41 ↔ 87, 12 ↔ 29, and every code lists tea, fruit, flavour, sugar.
87 29 05 73 is tea 41, fruit 12: 53 grams of fruit and tea.

The answer is fruit + tea. ``rows`` are (fruit, sugar, tea, flavour) → codes. ``solve`` reads the value map off the duplicates and
then the order; ``check`` tries every order and every value-to-code map."""

PARAMS = {'rows': (((10, 28, 34, 10), ('73', '05', '05', '61')), ((12, 41, 10, 28), ('05', '29', '61', '87')), ((41, 34, 28, 28), ('61', '87', '61', '73'))), 'code': ('87', '29', '05', '73')}
ANSWER = 53
VARIANTS = [{'code': ('61', '29', '73', '05')}, {'code': ('05', '87', '29', '61')}, {'code': ('73', '73', '87', '29')}]


def solve(rows=(((10, 28, 34, 10), ('73', '05', '05', '61')), ((12, 41, 10, 28), ('05', '29', '61', '87')), ((41, 34, 28, 28), ('61', '87', '61', '73'))), code=('87', '29', '05', '73')):
    from itertools import permutations
    for order in permutations(range(4)):
        vmap, ok = {}, True
        for vals, codes in rows:
            for pos, c in zip(order, codes):
                if vmap.setdefault(c, vals[pos]) != vals[pos]:
                    ok = False
        if ok and len(set(vmap.values())) == len(vmap):
            vals = {pos: vmap[c] for pos, c in zip(order, code)}
            return vals[0] + vals[2]
    return None


def check(rows=(((10, 28, 34, 10), ('73', '05', '05', '61')), ((12, 41, 10, 28), ('05', '29', '61', '87')), ((41, 34, 28, 28), ('61', '87', '61', '73'))), code=('87', '29', '05', '73')):
    from itertools import permutations
    codes = sorted({c for _, cs in rows for c in cs})
    values = sorted({v for vs, _ in rows for v in vs})
    out = set()
    for perm in permutations(values, len(codes)):
        m = dict(zip(codes, perm))
        for order in permutations(range(4)):
            if all(all(vs[order[i]] == m[cs[i]] for i in range(4)) for vs, cs in rows):
                got = [None] * 4
                for i in range(4):
                    got[order[i]] = m[code[i]]
                out.add(got[0] + got[2])
    return out.pop() if len(out) == 1 else tuple(sorted(out))
