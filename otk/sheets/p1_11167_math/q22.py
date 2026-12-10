"""ข้อ 22 — plates of 7, 3, 4 and 6 even out at 5, which takes 3 moves (2 + 1 from the full plates).

The answer is the fewest single moves that make every plate equal. ``check`` moves one piece at a time from the fullest plate to the emptiest."""

PARAMS = {'plates': [7, 3, 4, 6]}
ANSWER = 3
VARIANTS = [{'plates': [8, 2, 4, 6]}, {'plates': [5, 5, 5, 5]}, {'plates': [9, 1, 1, 5]}]


def solve(plates=[7, 3, 4, 6]):
    m, r = divmod(sum(plates), len(plates))
    return sum(x - m for x in plates if x > m) if r == 0 else None


def check(plates=[7, 3, 4, 6]):
    p = list(plates)
    k = 0
    while max(p) != min(p):
        p[p.index(max(p))] -= 1
        p[p.index(min(p))] += 1
        k += 1
        if k > 1000:
            return None
    return k
