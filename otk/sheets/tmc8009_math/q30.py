"""ข้อ 30 — If everybody helps d days, 9n ≤ 51d ≤ 10n. d = 1 leaves no n, d = 2 gives n = 11 (3 days with 10 and 8 with 9 pupils).

``check`` makes a plan day by day; pupils is the 51."""
PARAMS = {'pupils': 51}
ANSWER = 11
VARIANTS = [{'pupils': 35}]


def solve(pupils=51):
    n = 1
    while not any(9 * n <= pupils * d <= 10 * n for d in range(1, n + 1)):
        n += 1
    return n


def check(pupils=51):
    for n in range(1, 200):
        for tens in range(n + 1):
            total = 10 * tens + 9 * (n - tens)
            if total % pupils == 0:
                # give the places out in turn: nobody comes twice on one day
                days, k = [0] * pupils, 0
                for day in range(n):
                    for _ in range(10 if day < tens else 9):
                        days[k % pupils] += 1
                        k += 1
                if len(set(days)) == 1:
                    return n
