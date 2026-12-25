"""ข้อ 3 — m and −m give the same set, so m is never the only one; 2 and 3 are in 2𝕀 ∪ 3𝕀 but 5 is not. Both are false.

``positive`` says whether m must be positive and ``second`` is the joining in (2), | or + (all sums). The answer is ((1), (2)). ``check``
compares the sets between −60 and 60."""
PARAMS = {'positive': False, 'second': '|'}
ANSWER = (False, False)
VARIANTS = [{'positive': True}, {'second': '+'}, {'positive': True, 'second': '+'}]


def solve(positive, second):
    return positive, second == '+'


def check(positive, second):
    line = range(-60, 61)
    sets = {m: frozenset(k for k in line if (k == 0 if m == 0 else k % m == 0)) for m in line}
    one = two = True
    for p in range(1, 7):
        for q in range(1, 7):
            meet = sets[p] & sets[q]
            one &= sum(sets[m] == meet for m in line if m > 0 or not positive) == 1
            join = sets[p] | sets[q] if second == '|' else {a + b for a in sets[p] for b in sets[q] if -60 <= a + b <= 60}
            two &= any(sets[m] == join for m in line)
    return one, two
