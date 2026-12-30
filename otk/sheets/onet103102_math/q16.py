"""ข้อ 16 — A prism needs two squares and four rectangles, a hexagonal pyramid one hexagon and six triangles; discs make no ball and a cylinder needs whole discs. The answer is the option number.

``check`` compares the pieces with the faces; n is the number of triangles."""
PARAMS = {'n': 6}
ANSWER = 1
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 1 if n == 6 else None


def check(n=6):
    need = {'B': {'disc': 2, 'rectangle': 1}, 'C': {'square': 2, 'rectangle': 4}, 'D': {'hexagon': 1, 'triangle': 6}}
    have = {'A': {'disc': 4}, 'B': {'half disc': 2, 'rectangle': 1}, 'C': {'square': 2, 'rectangle': 4}, 'D': {'hexagon': 1, 'triangle': n}}
    return next((k for k, w in enumerate(('DC', 'CB', 'BA', 'AD'), 1) if all(x in need and need[x] == have[x] for x in w)), None)

