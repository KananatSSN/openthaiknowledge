"""ข้อ 22 — Seven numbers on the way.

``check`` walks back from B; p is the product."""
PARAMS = {'p': 191100}
ANSWER = 47
VARIANTS = [{'p': 154000}]


def solve(p=191100):
    grid = [(5, 7, 13, 5), (10, 2, 17, 19), (7, 22, 7, 10), (3, 5, 14, 9), (6, 7, 11, 13)]
    sums = set()
    todo = [(r, 0, 1, 0, frozenset()) for r in range(5)]
    while todo:
        r, c, product, total, seen = todo.pop()
        if not (0 <= r < 5 and 0 <= c < 4) or (r, c) in seen:
            continue
        product, total, seen = product * grid[r][c], total + grid[r][c], seen | {(r, c)}
        if p % product:
            continue
        if c == 3 and product == p:
            sums.add(total)
        todo += [(r + a, c + b, product, total, seen) for a, b in ((0, 1), (1, 0), (-1, 0), (0, -1))]
    assert len(sums) == 1
    return sums.pop()


def check(p=191100):
    grid = [(5, 7, 13, 5), (10, 2, 17, 19), (7, 22, 7, 10), (3, 5, 14, 9), (6, 7, 11, 13)]
    found = set()


    def back(r, c, left, path):
        if left % grid[r][c]:
            return
        left //= grid[r][c]
        path = [*path, (r, c)]
        if c == 0 and left == 1:
            found.add(sum(grid[a][b] for a, b in path))
        for a, b in ((r, c - 1), (r - 1, c), (r + 1, c), (r, c + 1)):
            if 0 <= a < 5 and 0 <= b < 4 and (a, b) not in path:
                back(a, b, left, path)


    for r in range(5):
        back(r, 3, p, [])
    return found.pop() if len(found) == 1 else None

