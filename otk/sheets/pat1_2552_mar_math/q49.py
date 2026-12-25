"""ข้อ 49 — ค and ฉ stand together, ฉ before ก, and ก beside ง. With จ fourth, ง can be fifth (and so can ก, who is not offered).

``place`` is the 5. The answer lists the choices ข, ค, ง, ฉ that can stand there. ``solve`` moves the pair คฉ about; ``check`` lists all
orders."""
from itertools import permutations

PARAMS = {'place': 5}
ANSWER = (3,)
VARIANTS = [{'place': 1}, {'place': 2}, {'place': 6}]


def solve(place):
    out = set()
    for f in (2, 3, 6):                                   # ฉ, with ค just before; จ has place 4
        free = [k for k in (1, 2, 3, 5, 6) if k not in (f, f - 1)]
        for b in free:
            g = [k for k in free if k != b]
            if abs(f - b) == 1 or abs(g[0] - g[1]) != 1:
                continue
            for a, d in (g, g[::-1]):
                if f < a:
                    out |= {n for n, k in zip('ขคงฉ', (b, f - 1, d, f)) if k == place}
    return tuple(i for i, n in enumerate('ขคงฉ', 1) if n in out)


def check(place):
    out = set()
    for row in permutations('กขคงจฉ'):
        at = {n: k for k, n in enumerate(row, 1)}
        if (abs(at['ฉ'] - at['ข']) != 1 and at['ฉ'] < at['ก'] and abs(at['ก'] - at['ง']) == 1 and at['จ'] == 4
                and at['ฉ'] == at['ค'] + 1):
            out.add(row[place - 1])
    return tuple(i for i, n in enumerate('ขคงฉ', 1) if n in out)
