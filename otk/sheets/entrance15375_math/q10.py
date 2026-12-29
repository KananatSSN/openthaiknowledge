"""ข้อ 10 — first digit 4: last from 0, 2, 6 gives 3 · 20; first digit 5: last from 0, 2, 4, 6 gives 4 · 20; 140 in all.

``check`` tests every even number between the two ends."""
PARAMS = {'lo': 4000, 'hi': 6000, 'top': 6}
ANSWER = 140
VARIANTS = [{'top': 7}, {'lo': 3000}]


def solve(lo=4000, hi=6000, top=6):
    total = 0
    for first in range(lo // 1000, hi // 1000):
        last = sum(d != first for d in range(0, top + 1, 2))
        total += last * (top - 1) * (top - 2)
    return total


def check(lo=4000, hi=6000, top=6):
    return sum(len(set(str(n))) == 4 and max(str(n)) <= str(top) for n in range(lo + 2, hi, 2))
