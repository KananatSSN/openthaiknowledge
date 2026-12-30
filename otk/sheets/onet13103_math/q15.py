"""ข้อ 15 — 21 of 70 boxes are 30 %, so 100 − 60 − 30 = 10.

``check`` counts the boxes; w is the 21."""
PARAMS = {'w': 21}
ANSWER = 10
VARIANTS = [{'w': 14}]


def solve(w=21):
    return 40 - w * 100 // 70


def check(w=21):
    wood = 70 * 60 // 100
    return (70 - wood - w) * 100 // 70
