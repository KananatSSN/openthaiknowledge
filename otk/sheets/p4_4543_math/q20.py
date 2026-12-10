"""ข้อ 20 — not meeting the standard means below plus above: ป.4 has 6 + 2 = 8, the most (option 4).

Each grade is (meeting, below, above). The answer is the grade with the most pupils outside the standard. ``check`` compares each grade with every other."""

PARAMS = {'grades': ['ป.1', 'ป.2', 'ป.3', 'ป.4', 'ป.5', 'ป.6'], 'rows': [(20, 2, 5), (21, 3, 2), (20, 1, 0), (22, 6, 2), (24, 2, 4), (18, 1, 6)]}
ANSWER = "ป.4"
VARIANTS = [{'rows': [(20, 2, 7), (21, 3, 2), (20, 1, 0), (22, 6, 0), (24, 2, 4), (18, 1, 6)]}, {'rows': [(20, 2, 5), (21, 3, 2), (20, 1, 0), (22, 3, 2), (24, 2, 4), (18, 1, 9)]}, {'rows': [(20, 2, 5), (21, 9, 2), (20, 1, 0), (22, 6, 2), (24, 2, 4), (18, 1, 6)]}]


def solve(grades=['ป.1', 'ป.2', 'ป.3', 'ป.4', 'ป.5', 'ป.6'], rows=[(20, 2, 5), (21, 3, 2), (20, 1, 0), (22, 6, 2), (24, 2, 4), (18, 1, 6)]):
    t = [b + a for _, b, a in rows]
    return grades[t.index(max(t))] if t.count(max(t)) == 1 else None


def check(grades=['ป.1', 'ป.2', 'ป.3', 'ป.4', 'ป.5', 'ป.6'], rows=[(20, 2, 5), (21, 3, 2), (20, 1, 0), (22, 6, 2), (24, 2, 4), (18, 1, 6)]):
    for g, (_, b, a) in zip(grades, rows):
        if all(b + a > b2 + a2 for g2, (_, b2, a2) in zip(grades, rows) if g2 != g):
            return g
    return None
