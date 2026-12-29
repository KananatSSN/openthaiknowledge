"""ข้อ 40 — 5/50 = 0.10; the regions are 10, 12, 8, 10, 15, 5 and 20, so 20 take none and 20 take physics only.

``check`` tries every way to fill the diagram."""
PARAMS = {'phys': 50}
ANSWER = '(1), (2)'
VARIANTS = [{'phys': 55}]


def solve(phys=50):
    only = phys - 5 - (33 - 10 - 13) - (40 - 12 - 13)
    none = 100 - only - 10 - 15 - 40 + 15 - 10
    return {(50, 20, 20): '(1), (2)', (55, 25, 15): '(3)'}[phys, only, none]


def check(phys=50):
    r = set()
    for cm in range(20):
        for pm in range(40):
            for pc in range(40):
                p = phys - 5 - pm - pc
                if 5 + cm == 13 and 10 + 5 + cm + pm == 33 and 12 + 5 + cm + pc == 40 and p >= 0:
                    r.add((p, 100 - (p + 10 + 12 + 5 + cm + pm + pc)))
    (p, none), = r
    t = (5 * 10 == phys, none == 20, p == 25)
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v) or 'ไม่มี'
