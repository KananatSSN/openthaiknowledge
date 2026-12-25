"""ข้อ 16 — only the terms after n = 100 count: aₙ is 2 there and converges, bₙ = n²/(2n + 1) grows without end.

``a`` and ``b`` are the rules (up to 100, after 100): 'two', 'grow' for n²/(2n + 1), 'half' for n/(2n + 1). The answer is whether aₙ and bₙ
converge. ``check`` compares terms far out."""
PARAMS = {'a': ('grow', 'two'), 'b': ('two', 'grow')}
ANSWER = (True, False)
VARIANTS = [{'a': ('two', 'grow'), 'b': ('grow', 'two')}, {'b': ('grow', 'half')}, {'a': ('half', 'grow')}]


def solve(a, b):
    return a[1] != 'grow', b[1] != 'grow'


def check(a, b):
    value = {'two': lambda n: 2, 'grow': lambda n: n * n / (2 * n + 1), 'half': lambda n: n / (2 * n + 1)}
    term = lambda rule, n: value[rule[0 if n <= 100 else 1]](n)
    return tuple(max(abs(term(r, n) - term(r, 10 ** 6)) for n in range(10 ** 4, 10 ** 4 + 50)) < 0.01 for r in (a, b))
