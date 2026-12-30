"""ข้อ 7 — 2k² is even, so 2013 + 2k² is always odd; the others change with k.

``check`` tries many k; c is the 2013."""
PARAMS = {'c': 2013}
ANSWER = (1,)
VARIANTS = [{'c': 2014}]


def solve(c=2013):
    # parity for k even and k odd
    forms = {1: (c, c), 2: (c, c + 1), 3: (c, c + 1), 4: (c, 2 * c), 5: (0, c)}
    return tuple(k for k, v in forms.items() if all(x % 2 for x in v))


def check(c=2013):
    forms = {1: lambda k: c + 2 * k * k, 2: lambda k: c + 13 * k, 3: lambda k: c + k ** 3, 4: lambda k: c + c * k, 5: lambda k: c * k}
    return tuple(n for n, f in forms.items() if all(f(k) % 2 == 1 for k in range(-20, 21)))

