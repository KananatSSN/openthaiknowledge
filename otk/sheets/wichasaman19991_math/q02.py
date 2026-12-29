"""ข้อ 2 — n(A) + n(B) = 166 + 74 = 240 and n(A) − n(B) = 12, so n(B) = 114.

``check`` tries every size of B."""

PARAMS = {'union': 166, 'both': 74, 'more': 12}
ANSWER = 114
VARIANTS = [{'more': 40}, {'union': 90, 'both': 30, 'more': 0}, {'both': 50}]


def solve(union=166, both=74, more=12):
    return (union + both - more) // 2


def check(union=166, both=74, more=12):
    sizes = [b for b in range(both, union + 1) if (b + more) + b - both == union]
    assert len(sizes) == 1
    return sizes[0]
