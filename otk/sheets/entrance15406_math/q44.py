"""ข้อ 44 — One number with x + x ≠ x², such as 1, makes the sentence false; one example cannot make it true.

``check`` tests the sentence and the reasons on many numbers."""
PARAMS = {'universe': 'R'}                      # or only {0, 2}
ANSWER = '4'
VARIANTS = [{'universe': '{0, 2}'}]


def solve(universe='R'):
    return '4' if universe == 'R' else '1, 3'


def check(universe='R'):
    G = [k / 4 for k in range(-40, 41)] if universe == 'R' else [0, 2]
    e = [x + x == x * x for x in G]
    every, some = all(e), any(e)
    t = (every and 2 + 2 == 2 ** 2 and 2 in G, every and 1 in G and 1 + 1 != 1, every and some, not every and not all(e), False)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
