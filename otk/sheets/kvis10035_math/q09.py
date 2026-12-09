"""ข้อ 8 — 149 members, recorded mean 169 cm; "คนที่ 75 ลงมา" counted 5 cm too tall and "คนที่ 78 ขึ้นไป" 1 cm too short.

Read as ranges (members 1–75 each +5, members 78–149 each −1): true mean = 169 − (375 − 72)/149 = 24878/149 ≈ 166.97. Read as the
single members 75 and 78 (the transcriber's reading): 169 − 4/149 = 25177/149 ≈ 168.97. Both readings are recorded, ranges first.
``solve`` corrects the total; ``check`` builds a list of true heights, applies the errors, and recomputes.
"""

PARAMS = {"n": 149, "mean": 169, "i": 75, "over": 5, "j": 78, "under": 1}
ANSWER = (24878 / 149, 25177 / 149)
VARIANTS = [{"over": 2}, {"i": 50, "j": 100}, {"n": 200, "mean": 150}]
TOL = 1e-9
NOTE = ("'คนที่ 75 ลงมา … คนที่ 78 ขึ้นไป' reads most naturally as ranges, which gives 24878/149; the transcriber read single members "
        "(25177/149). Both are recorded.")


def solve(n=149, mean=169, i=75, over=5, j=78, under=1):
    total = n * mean
    return ((total - i * over + (n - j + 1) * under) / n, (total - over + under) / n)


def check(n=149, mean=169, i=75, over=5, j=78, under=1):
    def true_mean(errors):
        recorded = [mean] * n
        recorded[0] += n * mean - sum(recorded)
        return sum(r - e for r, e in zip(recorded, errors)) / n

    ranges = [over if k <= i else (-under if k >= j else 0) for k in range(1, n + 1)]
    single = [over if k == i else (-under if k == j else 0) for k in range(1, n + 1)]
    return (true_mean(ranges), true_mean(single))
