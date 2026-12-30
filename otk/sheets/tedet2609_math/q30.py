"""ข้อ 30 — The second stick is the third and a white strip more. The answer is the option number.

``check`` compares the sticks for many widths of the strips; o lists the strips under the sticks (g grey, w white, b black)."""
from itertools import product

PARAMS = {'o': ('wbwgw', 'wgwbwgwb', 'gwbwgwb', 'wgwbwgw', 'gwbw')}
ANSWER = 2
VARIANTS = [{'o': ('wbwgw', 'gwbwgwb', 'wgwbwgwb', 'wgwbwgw', 'gwbw')}]


def solve(o=('wbwgw', 'wgwbwgwb', 'gwbwgwb', 'wgwbwgw', 'gwbw')):
    n = [[w.count(ch) for ch in 'gwb'] for w in o]
    return next(k for k, a in enumerate(n, 1) if all(x >= y for b in n for x, y in zip(a, b)))


def check(o=('wbwgw', 'wgwbwgwb', 'gwbwgwb', 'wgwbwgw', 'gwbw')):
    found = set()
    for g, w, b in product(range(1, 8), repeat=3):
        size = [sum({'g': g, 'w': w, 'b': b}[ch] for ch in t) for t in o]
        assert size.count(max(size)) == 1
        found.add(size.index(max(size)) + 1)
    return found.pop() if len(found) == 1 else None
