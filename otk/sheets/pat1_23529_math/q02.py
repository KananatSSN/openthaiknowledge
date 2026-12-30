"""ข้อ 2 — B = {5, 10, …, 95} has 19 members, so P(B) has 2¹⁹.

``check`` doubles the count for each member; N is the bound 100."""
PARAMS = {'N': 100}
ANSWER = 2 ** 19
VARIANTS = [{'N': 51}]


def solve(N=100):
    return 2 ** ((N - 1) // 5)


def check(N=100):
    subsets = 1
    for x in range(1, N):
        if x % 5 == 0:
            subsets += subsets
    return subsets
