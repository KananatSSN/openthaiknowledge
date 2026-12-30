"""ข้อ 29 — 32 + 8 + 2.

``check`` finds the place values from the four examples; w is the row of signs with 1 for the upright line."""
PARAMS = {'w': '101010'}
ANSWER = 42
VARIANTS = [{'w': '100101'}]


def solve(w='101010'):
    return int(w, 2)


def check(w='101010'):
    value = lambda s: sum(2 ** (len(s) - 1 - k) for k, c in enumerate(s) if c == '1')
    if [value(s) for s in ('1000', '1100', '11000', '110011')] != [8, 12, 24, 51]:
        return None
    return value(w)

