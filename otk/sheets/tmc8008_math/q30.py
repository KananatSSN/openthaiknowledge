"""ข้อ 30 — If everybody helps d days, 9n ≤ 44d ≤ 10n. d = 1 leaves no n, d = 2 gives n = 9 (7 days with 10 and 2 with 9 pupils).

``check`` makes a plan day by day; pupils is the 44."""
PARAMS = {'pupils': 44}
ANSWER = 9
VARIANTS = [{'pupils': 34}]


def solve(pupils=44):
    n = 1
    while not any(9 * n <= pupils * d <= 10 * n for d in range(1, n + 1)):
        n += 1
    return n


def check(pupils=44):
    n = 1
    while True:
        for tens in range(n + 1):
            sizes = [10] * tens + [9] * (n - tens)
            done = [0] * pupils
            for k in sizes:                                     # always the ones who have helped least
                for i in sorted(range(pupils), key=lambda j: done[j])[:k]:
                    done[i] += 1
            if min(done) == max(done):
                return n
        n += 1
