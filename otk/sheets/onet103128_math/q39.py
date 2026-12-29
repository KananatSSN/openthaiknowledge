"""ข้อ 39 — 20 people are 0.10, so there are 200; the other classes hold 150, so 31–40 has 50 people and x = 0.25.

``check`` adds up the relative frequencies."""
KNOWN = (10, 25, 35, 40, 20, 15, 3, 2)
PARAMS = {'known': KNOWN, 'share_of': 20, 'share': 0.10}
ANSWER = 0.25
VARIANTS = [{'share': 0.125}, {'known': (10, 25, 35, 50, 20, 15, 3, 2)}]


def solve(known=KNOWN, share_of=20, share=0.10):
    total = share_of / share
    return (total - sum(known)) / total


def check(known=KNOWN, share_of=20, share=0.10):
    return 1 - sum(f * share / share_of for f in known)
