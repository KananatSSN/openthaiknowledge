"""ข้อ 13 — For 0 < a < 1: aᵃ > a, so b > a gives aᵇ < aᵃ, and b < 1 gives aᵇ > a: a < c < b.

``check`` evaluates many a; the bounds of a are parameters."""
PARAMS = {'lo': 0.9, 'hi': 1}
ANSWER = 'a < c < b'
VARIANTS = [{'lo': 1, 'hi': 1.5}]


def solve(lo=0.9, hi=1):
    # for a > 1 both powers grow: a < aᵃ gives aᵃ < a^(aᵃ)
    return 'a < c < b' if hi <= 1 else 'a < b < c'


def check(lo=0.9, hi=1):
    orders = set()
    for k in range(1, 60):
        a = lo + (hi - lo) * k / 60
        b = a ** a
        orders.add(' < '.join(n for _, n in sorted([(a, 'a'), (b, 'b'), (a ** b, 'c')])))
    assert len(orders) == 1
    return orders.pop()
