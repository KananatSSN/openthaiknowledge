"""ข้อ 26 — 72 is 63 and 9.

``check`` cuts the paper along straight lines; r lists the numbers clockwise from the upper left corner and p their places."""
PARAMS = {'r': [8, 5, 4, 6, 5, 6, 2, 4, 10, 11, 1, 3, 5, 2], 'p': [[0, 3], [1, 3], [2, 3], [3, 3], [4, 3], [4, 2], [4, 1], [4, 0], [3, 0], [2, 0], [1, 0], [0, 0], [0, 1], [0, 2]]}
ANSWER = 63
VARIANTS = [{'r': [8, 5, 4, 6, 5, 6, 2, 4, 10, 11, 9, 3, 5, 2]}]


def solve(r=[8, 5, 4, 6, 5, 6, 2, 4, 10, 11, 1, 3, 5, 2], p=[[0, 3], [1, 3], [2, 3], [3, 3], [4, 3], [4, 2], [4, 1], [4, 0], [3, 0], [2, 0], [1, 0], [0, 0], [0, 1], [0, 2]]):
    total = sum(r)
    return total * 7 // 8 if total % 8 == 0 else None


def check(r=[8, 5, 4, 6, 5, 6, 2, 4, 10, 11, 1, 3, 5, 2], p=[[0, 3], [1, 3], [2, 3], [3, 3], [4, 3], [4, 2], [4, 1], [4, 0], [3, 0], [2, 0], [1, 0], [0, 0], [0, 1], [0, 2]]):
    found = set()
    for a in range(-9, 10):
        for b in range(-9, 10):
            for c in range(-60, 60):
                up = sum(x for x, (u, v) in zip(r, p) if a * u + b * v > c + 0.5)
                if up == 7 * (sum(r) - up):
                    found.add(up)
    return found.pop() if len(found) == 1 else None

