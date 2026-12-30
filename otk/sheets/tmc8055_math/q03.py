"""ข้อ 3 — Mice : cats : dogs = 105 : 14 : 6, together 125 parts of 7 animals, so cats and dogs are 20 · 7 = 140.

``check`` tries the number of cats; total is the 875."""
PARAMS = {'total': 875}
ANSWER = 140
VARIANTS = [{'total': 500}]


def solve(total=875):
    return total * (14 + 6) // (105 + 14 + 6)


def check(total=875):
    for cats in range(14, total, 14):
        mice, dogs = cats * 15 // 2, cats * 3 // 7
        if mice + cats + dogs == total:
            return cats + dogs

