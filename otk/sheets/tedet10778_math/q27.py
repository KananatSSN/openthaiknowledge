"""ข้อ 27 — The columns are digits to the base 5: 142 − 82 = 60 = 0220. The answer is the option number.

``check`` adds with carries; o lists the options."""
PARAMS = {'o': ('1320', '0220', '0044', '0204', '0210')}
ANSWER = 2
VARIANTS = [{'o': ('1320', '0204', '0044', '0220', '0210')}]


def solve(o=('1320', '0220', '0044', '0204', '0210')):
    for s, v in (('0003', 3), ('0012', 7), ('0114', 34), ('1210', 180)):
        assert int(s, 5) == v
    return next(k for k, s in enumerate(o, 1) if int(s, 5) == int('1032', 5) - int('0312', 5))


def check(o=('1320', '0220', '0044', '0204', '0210')):
    def add(a, b):
        out, carry = '', 0
        for x, y in zip(reversed(a), reversed(b)):
            carry, d = divmod(int(x) + int(y) + carry, 5)
            out = str(d) + out
        return out
    ok = [k for k, s in enumerate(o, 1) if add('0312', s) == '1032']
    return ok[0] if len(ok) == 1 else None

