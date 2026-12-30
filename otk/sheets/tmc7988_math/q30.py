"""ข้อ 30 — Every box is emptied by some of the k amounts, so 150 ≤ 2ᵏ − 1 and k ≥ 8; the amounts 128, 64, …, 1 are enough.

``check`` empties the boxes by halving and shows that the sums of 7 amounts are too few; n is the 150."""
PARAMS = {'n': 150}
ANSWER = 8
VARIANTS = [{'n': 100}]


def solve(n=150):
    k = 0
    while 2 ** k - 1 < n:
        k += 1
    return k


def check(n=150):
    boxes, count = set(range(1, n + 1)), 0
    while boxes:
        take = (max(boxes) + 1) // 2
        boxes = {b - take if b >= take else b for b in boxes} - {0}
        count += 1
    # one move joins at most two different amounts into one: n + 1 amounts (0 too) become at least half as many
    kinds, least = n + 1, 0
    while kinds > 1:
        kinds, least = (kinds + 1) // 2, least + 1
    assert count == least
    return count
