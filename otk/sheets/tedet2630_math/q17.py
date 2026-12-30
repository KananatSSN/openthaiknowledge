"""ข้อ 17 — 3 · 2 + 6 · 5.

``check`` tries the numbers of hands; w is the 3 winners."""
PARAMS = {'w': 3}
ANSWER = 36
VARIANTS = [{'w': 4}]


def solve(w=3):
    return 2 * w + 5 * (9 - w)


def check(w=3):
    beaten = {'rock': 'scissors', 'scissors': 'paper', 'paper': 'rock'}['scissors']
    hands = ['scissors'] * w + [beaten] * (9 - w)
    return sum({'rock': 0, 'scissors': 2, 'paper': 5}[h] for h in hands)

