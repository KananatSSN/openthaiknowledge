"""ข้อ 17 — the coconut is 4 m and the mango 3 m 50 cm, so the mango is 50 cm shorter (option 3).

Each height is (metres, centimetres). The answer is (the shorter tree, how many centimetres shorter). ``check`` counts up from the shorter in centimetres."""

PARAMS = {'coconut': (4, 0), 'mango': (3, 50)}
ANSWER = ("มะม่วง", 50)
VARIANTS = [{'mango': (2, 50)}, {'coconut': (3, 20)}, {'coconut': (5, 5), 'mango': (4, 95)}]


def solve(coconut=(4, 0), mango=(3, 50)):
    c, m = 100 * coconut[0] + coconut[1], 100 * mango[0] + mango[1]
    return ('มะม่วง', c - m) if m < c else ('มะพร้าว', m - c)


def check(coconut=(4, 0), mango=(3, 50)):
    c, m = 100 * coconut[0] + coconut[1], 100 * mango[0] + mango[1]
    lo, hi = min(c, m), max(c, m)
    k = 0
    while lo + k < hi:
        k += 1
    return ('มะม่วง' if m == lo else 'มะพร้าว', k)
