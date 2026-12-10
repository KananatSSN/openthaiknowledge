"""ข้อ 28 — the 193-seat party governs without the 118-seat party, adding any of 74, 58, 22, 35 to pass 250: 12 of the 16 subsets.

The answer is the number of coalitions. ``check`` lists the subsets."""

PARAMS = {'lead': 193, 'small': (74, 58, 22, 35), 'need': 250}
ANSWER = 12
VARIANTS = [{'need': 300}, {'lead': 180}, {'small': (74, 58, 22)}]


def solve(lead=193, small=(74, 58, 22, 35), need=250):
    sums = {0: 1}
    for s in small:
        new = dict(sums)
        for k, c in sums.items():
            new[k + s] = new.get(k + s, 0) + c
        sums = new
    return sum(c for k, c in sums.items() if lead + k > need)


def check(lead=193, small=(74, 58, 22, 35), need=250):
    from itertools import combinations
    return sum(1 for r in range(len(small) + 1) for c in combinations(small, r) if lead + sum(c) > need)
