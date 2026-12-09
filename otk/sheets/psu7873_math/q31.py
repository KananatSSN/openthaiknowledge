"""ข้อ 31 — 625 alone exceeds 555, so the sets are the non-empty subsets of {1, 5, 25, 125} (sums up to 156): 15.

The answer is the count. ``check`` lists subsets of exponents and adds."""

PARAMS = {'base': 5, 'cap': 555}
ANSWER = 15
VARIANTS = [{'cap': 200}, {'cap': 700}, {'base': 3, 'cap': 100}]


def solve(base=5, cap=555):
    powers = []
    p = 1
    while p <= cap:
        powers.append(p)
        p *= base
    # count subsets with sum ≤ cap by dynamic programming
    ways = {0: 1}
    for q in powers:
        nxt = dict(ways)
        for s, w in ways.items():
            if s + q <= cap:
                nxt[s + q] = nxt.get(s + q, 0) + w
        ways = nxt
    return sum(w for s, w in ways.items() if s >= 1)


def check(base=5, cap=555):
    from itertools import combinations
    count = 0
    for k in range(1, 12):
        for es in combinations(range(12), k):
            if 1 <= sum(base ** e for e in es) <= cap:
                count += 1
    return count
