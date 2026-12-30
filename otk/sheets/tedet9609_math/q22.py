"""ข้อ 22 — Boxes 3 and 4 have to change once. The answer is the option number.

``check`` counts how often each box changes; e lists the boxes that are open at the end."""
PARAMS = {'e': (1, 3)}
ANSWER = 4
VARIANTS = [{'e': (2, 4)}]


def solve(e=(1, 3)):
    wire = {'A': {1, 2}, 'B': {2, 4}, 'C': {1, 3}, 'D': {3, 4}}
    for k, left in enumerate('ABCD', 1):
        box = {1, 4}
        for s in 'ABCD':
            if s != left:
                box ^= wire[s]
        if box == set(e):
            return k
    return 5


def check(e=(1, 3)):
    # all four switches together change nothing, so the switch left out changes exactly the right boxes
    change = sorted(set(e) ^ {1, 4})
    return {(1, 2): 1, (2, 4): 2, (1, 3): 3, (3, 4): 4}.get(tuple(change), 5)

