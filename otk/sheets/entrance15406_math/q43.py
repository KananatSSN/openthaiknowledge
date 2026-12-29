"""ข้อ 43 — (x − 3)(x − 4) = 0 holds when x = 3 or x = 4. 1, 2 and 5 are false for one of the roots, and "x = 3, 4" does not say which word joins them.

``check`` tests the statements for many numbers."""
PARAMS = {'c': 12}                              # x² − 7x + 12, or x² − 6x + 9 with c = 9
ANSWER = '4'
VARIANTS = [{'c': 9}]


def solve(c=12):
    return '4' if c == 12 else '1, 4'


def check(c=12):
    b = 7 if c == 12 else 6
    G = [k / 4 for k in range(-40, 41)]
    root = [x for x in G if x * x - b * x + c == 0]
    clear = (True, True, False, True, True)     # 3 has no joining word
    t = (lambda x: x == 3, lambda x: x == 4, lambda x: x in (3, 4), lambda x: x == 3 or x == 4, lambda x: x == 3 and x == 4)
    return ', '.join(str(i) for i, (f, k) in enumerate(zip(t, clear), 1) if k and root and all(f(x) for x in root))
