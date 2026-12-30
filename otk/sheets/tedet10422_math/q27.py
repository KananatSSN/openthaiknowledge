"""ข้อ 27 — 1 or 3 in the tens, then 3 · 2.

``check`` goes through all numbers; h is the hundreds digit."""
PARAMS = {'h': 5}
ANSWER = 12
VARIANTS = [{'h': 7}]


def solve(h=5):
    tens = [t for t in (1, 3, 5, 7, 9) if t < h]
    return len(tens) * 3 * 2


def check(h=5):
    count = 0
    for n in range(1000, 10000):
        t = str(n)
        count += set(t) <= set('13579') and len(set(t)) == 4 and int(t[1]) == h and t[1] > t[2]
    return count

