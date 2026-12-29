"""ข้อ 30 — the four rooms go round in 3! ways, and inside them 3! 3! 2! 2!.

``check`` seats one person first and goes round, never leaving a room half seated."""
from math import factorial, prod

PARAMS = {'rooms': (3, 3, 2, 2)}
ANSWER = 864
VARIANTS = [{'rooms': (3, 2, 2)}, {'rooms': (2, 2, 2, 2)}]


def solve(rooms=(3, 3, 2, 2)):
    return factorial(len(rooms) - 1) * prod(map(factorial, rooms))


def check(rooms=(3, 3, 2, 2)):
    people = [(r, i) for r, n in enumerate(rooms) for i in range(n)]

    def fill(row):
        if len(row) == len(people):
            # a room may be cut only at the seam
            cuts = sum(a[0] != b[0] for a, b in zip(row, row[1:] + row[:1]))
            return cuts == len(rooms)
        total = 0
        for p in people:
            if p in row:
                continue
            seen = [q[0] for q in row]
            closed = {a for a, b in zip(seen, seen[1:]) if a != b} - {seen[0]}
            if p[0] not in closed and (p[0] != seen[0] or seen[-1] == p[0] or len(set(seen)) == len(rooms)):
                total += fill([*row, p])
        return total
    return fill([people[0]])
