"""ข้อ 9 — Down, down, right and down to the circle. The answer is the option number.

``check`` follows the cells backwards from each way out; t is the table, 0 for the start, and o the ways out of the options."""
PARAMS = {'t': ((0, 110, 80, 20), (100, 80, 99, 100), (100, 100, 200, 100), (110, 100, 180, 105)), 'o': ((3, 1), (3, 2), (2, 3), (1, 3), None)}
ANSWER = 1
VARIANTS = [{'t': ((0, 110, 80, 20), (100, 80, 99, 100), (100, 100, 100, 100), (110, 101, 180, 105)), 'o': ((3, 1), (3, 2), (2, 3), None, None)}]


def solve(t=((0, 110, 80, 20), (100, 80, 99, 100), (100, 100, 200, 100), (110, 100, 180, 105)), o=((3, 1), (3, 2), (2, 3), (1, 3), None)):
    seen, todo = set(), [(1, 0), (0, 1)]
    while todo:
        r, c = todo.pop()
        if (r, c) in seen or not (0 <= r < 4 and 0 <= c < 4) or t[r][c] != 100:
            continue
        seen.add((r, c))
        todo += [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
    hit = [k for k, p in enumerate(o, 1) if p in seen]
    return hit[0] if len(hit) == 1 else None


def check(t=((0, 110, 80, 20), (100, 80, 99, 100), (100, 100, 200, 100), (110, 100, 180, 105)), o=((3, 1), (3, 2), (2, 3), (1, 3), None)):
    good = {(r, c) for r in range(4) for c in range(4) if t[r][c] in (0, 100)}
    hit = []
    for k, p in enumerate(o, 1):
        zone = {p} & good
        for _ in range(16):
            zone |= {(r, c) for r, c in good for a, b in zone if abs(r - a) + abs(c - b) == 1}
        if (0, 0) in zone:
            hit.append(k)
    return hit[0] if len(hit) == 1 else None

