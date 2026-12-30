"""ข้อ 19 — 13k signs, or 13k − 1 with one at the point of contact. The answer is the option number.

``check`` puts signs on both circles; o lists the statements."""
PARAMS = {'o': ('odd', 'even', '0', '-2', '-1')}
ANSWER = 4
VARIANTS = [{'o': ('odd', '-2', '0', 'even', '-1')}]


def solve(o=('odd', 'even', '0', '-2', '-1')):
    return o.index('-2') + 1


def check(o=('odd', 'even', '0', '-2', '-1')):
    counts = set()
    for k in range(1, 30):
        a, b = 5 * k, 8 * k
        counts |= {a + b, a + b - 1}             # without or with a common sign at the point of contact
    test = {'odd': lambda n: n % 2 == 1, 'even': lambda n: n % 2 == 0, '0': lambda n: n % 13 == 0, '-2': lambda n: n % 13 == 11, '-1': lambda n: n % 13 == 12}
    bad = [i for i, s in enumerate(o, 1) if not any(test[s](n) for n in counts)]
    return bad[0] if len(bad) == 1 else None

