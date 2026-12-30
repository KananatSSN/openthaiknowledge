"""ข้อ 1 — a⁴ − 1 is not 0 for a = 0, but a² − a is. The answer is the option number.

``check`` divides the values; order lists the options."""
PARAMS = {'order': ('a+1', 'a-1', 'aa+1', 'aa-1', 'aa-a')}
ANSWER = 5
VARIANTS = [{'order': ('a+1', 'aa-a', 'aa+1', 'aa-1', 'a-1')}]


def solve(order=('a+1', 'a-1', 'aa+1', 'aa-1', 'aa-a')):
    return order.index('aa-a') + 1


def check(order=('a+1', 'a-1', 'aa+1', 'aa-1', 'aa-a')):
    f = {'a+1': lambda a: a + 1, 'a-1': lambda a: a - 1, 'aa+1': lambda a: a * a + 1, 'aa-1': lambda a: a * a - 1, 'aa-a': lambda a: a * a - a}
    bad = [k for k, s in enumerate(order, 1) if any((a ** 4 - 1) % f[s](a) for a in range(2, 30))]
    return bad[0] if len(bad) == 1 else None

