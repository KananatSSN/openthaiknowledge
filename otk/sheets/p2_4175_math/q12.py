"""ข้อ 12 — 58 mangosteens in 5, 6 or 7 bags leave 3, 4 or 2 over; 7 bags leave the least (option 3).

Each option is a number of bags. The answer is the 1-based option with the smallest remainder. ``check`` deals the fruit round the bags until a round cannot be completed."""

PARAMS = {'n': 58, 'opts': [5, 6, 7]}
ANSWER = 3
VARIANTS = [{'n': 59}, {'n': 55}, {'opts': [7, 6, 5]}]


def solve(n=58, opts=[5, 6, 7]):
    r = [n % b for b in opts]
    return r.index(min(r)) + 1 if r.count(min(r)) == 1 else None


def check(n=58, opts=[5, 6, 7]):
    rem = []
    for b in opts:
        left = n
        while left >= b:
            left -= b
        rem.append(left)
    for i, x in enumerate(rem):
        if all(x < y for j, y in enumerate(rem) if j != i):
            return i + 1
    return None
