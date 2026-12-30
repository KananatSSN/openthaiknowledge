"""ข้อ 11 — Three cells that meet have three different colours, and then every other cell is forced: 3! = 6.

``check`` colours the cells one by one; colours is the 3."""
PARAMS = {'colours': 3}
ANSWER = 6
VARIANTS = [{'colours': 2}, {'colours': 4}]


def solve(colours=3):
    # colour the middle row and count the rows of five that fit to it with a transfer step
    if colours < 3:
        return 0
    k = colours
    middle = [[c] for c in range(k)]
    for _ in range(3):
        middle = [m + [c] for m in middle for c in range(k) if c != m[-1]]
    total = 0
    for m in middle:
        ways = {c: 1 for c in range(k) if c != m[0]}
        for i in range(1, 5):
            near = m[i - 1:i + 1]
            ways = {c: sum(n for d, n in ways.items() if d != c) for c in range(k) if c not in near}
        total += sum(ways.values()) ** 2
    return total


def check(colours=3):
    cells = [(0, i) for i in range(5)] + [(1, i) for i in range(4)] + [(2, i) for i in range(5)]
    near = {}
    for r, i in cells:
        near[r, i] = [(r, i - 1)] + ([(0, i), (0, i + 1)] if r == 1 else [(1, i - 1), (1, i)] if r == 2 else [])

    def count(k, done):
        if k == len(cells):
            return 1
        used = {done.get(c) for c in near[cells[k]]}
        return sum(count(k + 1, {**done, cells[k]: c}) for c in range(colours) if c not in used)
    return count(0, {})

