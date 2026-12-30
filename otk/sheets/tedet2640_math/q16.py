"""ข้อ 16 — Stripes, dots, flowers, flowers, dots, stripes. The answer is the option number.

``check`` folds the quilts; o lists the quilts (f flowers, s stripes, d dots, row by row)."""
PARAMS = {'o': ('s d f f d s', 's f d f d s', 'd f s s f d', 'ds ff sd', 'dd ff sd')}
ANSWER = 1
VARIANTS = [{'o': ('s f d f d s', 's d f f d s', 'd f s s f d', 'ds ff sd', 'dd ff sd')}]


def solve(o=('s d f f d s', 's f d f d s', 'd f s s f d', 'ds ff sd', 'dd ff sd')):
    def good(text):
        rows = text.split()
        cells = ''.join(rows)
        middle = rows[len(rows) // 3:-(len(rows) // 3)]
        return all(cells.count(c) == 2 for c in 'fsd') and set(''.join(middle)) == {'f'} and rows == rows[::-1] and rows == [r[::-1] for r in rows]
    return [good(t) for t in o].index(True) + 1


def check(o=('s d f f d s', 's f d f d s', 'd f s s f d', 'ds ff sd', 'dd ff sd')):
    fit = []
    for k, text in enumerate(o, 1):
        rows = text.split()
        n, w = len(rows), len(rows[0])
        place = {(2 * r + 1 - n, 2 * c + 1 - w): rows[r][c] for r in range(n) for c in range(w)}
        same = all(place[-r, c] == v == place[r, -c] for (r, c), v in place.items())
        inner = sorted(place, key=lambda p: abs(p[0]))[:2]
        if same and all(place[p] == 'f' for p in inner) and sorted(place.values()) == list('ddffss'):
            fit.append(k)
    return fit[0] if len(fit) == 1 else None

