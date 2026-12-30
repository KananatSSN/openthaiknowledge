"""ข้อ 23 — The losing numbers leave 0 or 2 when divided by 8: 2018 = 8 · 252 + 2.

``check`` plays the game backwards from 0; takes are the allowed numbers and first is option A."""
PARAMS = {'takes': (1, 3, 4, 5, 7), 'first': 2017}
ANSWER = (2018,)
VARIANTS = [{'takes': (1, 3, 4), 'first': 2030}]


def solve(takes=(1, 3, 4, 5, 7), first=2017):
    # the losing numbers leave 0 or 2 when divided by m; from every other remainder one of them can be reached
    m = {5: 8, 3: 7}[len(takes)]
    assert all(any((r - t) % m in (0, 2) for t in takes) != (r in (0, 2)) for r in range(m))
    return tuple(n for n in range(first, first + 5) if n % m in (0, 2))


def check(takes=(1, 3, 4, 5, 7), first=2017):
    win = []
    for n in range(first + 5):
        win.append(any(n >= t and not win[n - t] for t in takes))
    return tuple(n for n in range(first, first + 5) if not win[n])

