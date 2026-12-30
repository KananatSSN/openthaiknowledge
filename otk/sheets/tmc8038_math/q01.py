"""ข้อ 1 — n = 3 · 3ˣ = 3ˣ⁺¹, so n² = 9ˣ⁺¹.

``check`` compares the options for several x; terms is the number of terms 3ˣ."""
PARAMS = {'terms': 3}
ANSWER = ('9^(x+1)',)
VARIANTS = [{'terms': 1}]
OPTIONS = {'3^(3x)': (3, 0), '9^(2x)': (4, 0), '9^(x+1)': (2, 2), '27^(2x)': (6, 0), '27^(6x)': (18, 0)}


def solve(terms=3):
    # n² = 3^(2x + 2k) for terms = 3^k; the options are 3^(ax + b)
    k = 0
    while 3 ** k < terms:
        k += 1
    return tuple(name for name, (a, b) in OPTIONS.items() if (a, b) == (2, 2 * k))


def check(terms=3):
    functions = {'3^(3x)': lambda x: 3 ** (3 * x), '9^(2x)': lambda x: 9 ** (2 * x), '9^(x+1)': lambda x: 9 ** (x + 1),
                 '27^(2x)': lambda x: 27 ** (2 * x), '27^(6x)': lambda x: 27 ** (6 * x)}
    return tuple(name for name, f in functions.items() if all((terms * 3 ** x) ** 2 == f(x) for x in (1, 2, 3)))

