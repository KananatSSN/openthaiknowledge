"""ข้อ 1.24 — n is 69, 72, 65 and 75 in the four diagrams: ง is largest.

The answer is the diagram (1 = ก … 4 = ง). ``check`` builds the rays around a point and measures the gap."""

PARAMS = {'figs': ((180, (38, 73)), (360, (111, 87, 90)), (180, (90, 25)), (360, (140, 145)))}
ANSWER = 4
VARIANTS = [{'figs': ((180, (38, 73)), (360, (111, 87, 90)), (180, (90, 15)), (360, (140, 145)))}, {'figs': ((180, (30, 70)), (360, (140, 145)))}, {'figs': ((180, (38, 73)), (360, (101, 87, 90)))}]


def solve(figs=((180, (38, 73)), (360, (111, 87, 90)), (180, (90, 25)), (360, (140, 145)))):
    n = [total - sum(parts) for total, parts in figs]
    return n.index(max(n)) + 1


def check(figs=((180, (38, 73)), (360, (111, 87, 90)), (180, (90, 25)), (360, (140, 145)))):
    n = []
    for total, parts in figs:
        a = 0.0
        for p in parts:
            a += p
        n.append(total - a)
    return n.index(max(n)) + 1
