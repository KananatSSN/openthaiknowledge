"""ข้อ 3.4 — Nakhon Si Thammarat is 15 squares on; three dice make 15 in 10 ordered ways, and 14 lands on "go anywhere" in 15 ways:
25 in all.

The answer is the number of throws. ``target`` and ``anywhere`` are the squares' positions on the 18-square ring. ``solve`` counts sums
by convolution; ``check`` lists every throw."""

PARAMS = {'target': 15, 'anywhere': 14, 'ring': 18}
ANSWER = 25
VARIANTS = [{'target': 16}, {'anywhere': 9}, {'target': 10, 'anywhere': 4}]


def solve(target=15, anywhere=14, ring=18):
    ways = {0: 1}
    for _ in range(3):
        nxt = {}
        for s, w in ways.items():
            for d in range(1, 7):
                nxt[s + d] = nxt.get(s + d, 0) + w
        ways = nxt
    return sum(w for s, w in ways.items() if s % ring in (target, anywhere))


def check(target=15, anywhere=14, ring=18):
    from itertools import product
    return sum(1 for t in product(range(1, 7), repeat=3) if sum(t) % ring == target or sum(t) % ring == anywhere)
