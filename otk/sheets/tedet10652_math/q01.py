"""ข้อ 1 — 542, 243 and 4 million years. The answer is the option number.

``check`` compares neighbours; o lists the options by the first letters."""
PARAMS = {'o': ['MAT', 'ATM', 'AMT', 'TMA', 'TAM']}
ANSWER = 5
VARIANTS = [{'o': ['ATM', 'AMT', 'TMA', 'TAM', 'MAT']}]


def solve(o=['MAT', 'ATM', 'AMT', 'TMA', 'TAM']):
    age = {'T': 542 * 10 ** 6, 'M': 4000000, 'A': 243000000}
    return o.index(''.join(sorted(age, key=age.get, reverse=True))) + 1


def check(o=['MAT', 'ATM', 'AMT', 'TMA', 'TAM']):
    age = dict(T=542, M=4, A=243)
    return next(k for k, t in enumerate(o, 1) if age[t[0]] > age[t[1]] > age[t[2]])

