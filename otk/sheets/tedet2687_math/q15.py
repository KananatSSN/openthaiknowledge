"""ข้อ 15 — 105 pips less the touching faces: twice 7 for the row and twice 6 on both other places.

``check`` tries the numbers of the touching faces; w is the number of dice in the row."""
PARAMS = {'w': 3}
ANSWER = 67
VARIANTS = [{'w': 5}]


def solve(w=3):
    return 21 * (w + 2) - 7 * (w - 1) - 2 * 6 - 2 * 6


def check(w=3):
    best = 999
    for a in range(1, 7):                     # right face of the first die; the row alternates a, 7 - a
        faces = [a if k % 2 == 0 else 7 - a for k in range(w - 1)]
        for top in set(range(1, 7)) - {a, 7 - a}:
            for front in set(range(1, 7)) - {a, 7 - a}:
                best = min(best, 21 * (w + 2) - 2 * (sum(faces) + top + front))
    return best

