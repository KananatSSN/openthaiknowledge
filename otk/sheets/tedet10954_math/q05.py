"""ข้อ 5 — All but the parallelogram and the right trapezium; s lists corners of the shapes.

``check`` folds each corner list on itself."""
PARAMS = {'s': {'triangle': [[0, 0], [2, 0], [1, 3]], 'parallelogram': [[0, 0], [4, 0], [6, 3], [2, 3]], 'half disc': [[0, 0], [6, 0], [5, 2], [3, 3], [1, 2]], 'star': [[0, 5], [1, 1], [5, 1], [2, -2], [3, -6], [0, -3], [-3, -6], [-2, -2], [-5, 1], [-1, 1]], 'right trapezium': [[0, 0], [3, 0], [3, 3], [0, 5]], 'heart': [[0, -4], [3, 0], [2, 3], [0, 1], [-2, 3], [-3, 0]], 'hexagon': [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]}}
ANSWER = 5
VARIANTS = [{'s': {'triangle': [[0, 0], [2, 0], [1, 3]], 'parallelogram': [[0, 0], [4, 0], [6, 3], [2, 3]], 'half disc': [[0, 0], [6, 0], [5, 2], [3, 3], [1, 2]], 'star': [[0, 5], [1, 1], [5, 1], [2, -2], [3, -6], [0, -3], [-3, -6], [-2, -2], [-5, 1], [-1, 1]], 'right trapezium': [[0, 0], [4, 0], [3, 3], [1, 3]], 'heart': [[0, -4], [3, 0], [2, 3], [0, 1], [-2, 3], [-3, 0]], 'hexagon': [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]}}]


def solve(s={'triangle': [[0, 0], [2, 0], [1, 3]], 'parallelogram': [[0, 0], [4, 0], [6, 3], [2, 3]], 'half disc': [[0, 0], [6, 0], [5, 2], [3, 3], [1, 2]], 'star': [[0, 5], [1, 1], [5, 1], [2, -2], [3, -6], [0, -3], [-3, -6], [-2, -2], [-5, 1], [-1, 1]], 'right trapezium': [[0, 0], [3, 0], [3, 3], [0, 5]], 'heart': [[0, -4], [3, 0], [2, 3], [0, 1], [-2, 3], [-3, 0]], 'hexagon': [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]}):
    def even(p):
        xs = [x for x, _ in p]
        m = min(xs) + max(xs)
        return {(m - x, y) for x, y in p} == {(x, y) for x, y in p}
    return sum(even(p) for p in s.values())


def check(s={'triangle': [[0, 0], [2, 0], [1, 3]], 'parallelogram': [[0, 0], [4, 0], [6, 3], [2, 3]], 'half disc': [[0, 0], [6, 0], [5, 2], [3, 3], [1, 2]], 'star': [[0, 5], [1, 1], [5, 1], [2, -2], [3, -6], [0, -3], [-3, -6], [-2, -2], [-5, 1], [-1, 1]], 'right trapezium': [[0, 0], [3, 0], [3, 3], [0, 5]], 'heart': [[0, -4], [3, 0], [2, 3], [0, 1], [-2, 3], [-3, 0]], 'hexagon': [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]}):
    count = 0
    for p in s.values():
        n = len(p)
        gap = [[(p[i][0] - p[j][0]) ** 2 + (p[i][1] - p[j][1]) ** 2 for j in range(n)] for i in range(n)]
        count += any(all(gap[i][j] == gap[(t - i) % n][(t - j) % n] for i in range(n) for j in range(n)) for t in range(n))
    return count

