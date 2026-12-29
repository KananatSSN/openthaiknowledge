"""ข้อ 32 — 5 like only ก and 10 only ข, so ก has 70, ข 64 and ค 65; statement 3 is wrong.

``check`` tries the number who like only ก."""
PARAMS = {'gap': 6}
ANSWER = '3'
VARIANTS = [{'gap': 16}]


def solve(gap=6):
    a = (15 + gap - 11) / 2
    x, y, z = a + 65, 15 - a + 54, 65
    return ', '.join(str(i) for i, t in enumerate((y < min(x, z), x + y + z == 199, a == 10, y == 64), 1) if not t)


def check(gap=6):
    for a in range(101):
        b = 100 - (20 + 22 + 11 + 23 + 9) - a
        votes = a + 20 + 22 + 23, b + 20 + 11 + 23, 9 + 22 + 11 + 23
        if b >= 0 and votes[0] - votes[1] == gap:
            truth = (votes[1] == min(votes) and votes.count(votes[1]) == 1, sum(votes) == 199, a == 10, votes[1] == 64)
            return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t)
