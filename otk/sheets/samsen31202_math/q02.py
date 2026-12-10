"""ข้อ 2 — the widest whole spacing is ห.ร.ม.(48, 76) = 4 m; planting every grid point including the borders takes 13 × 20 = 260
seedlings, 2340 baht.

The answer is the cost. ``check`` lists the grid points."""

PARAMS = {'w': 48, 'ln': 76, 'price': 9}
ANSWER = 2340
VARIANTS = [{'price': 12}, {'w': 60}, {'w': 36, 'ln': 84}]
NOTE = 'Trees stand on every grid point including the borders; counting only 12 × 19 squares would give choice 3 (2052).'


def solve(w=48, ln=76, price=9):
    import math
    g = math.gcd(w, ln)
    return (w // g + 1) * (ln // g + 1) * price


def check(w=48, ln=76, price=9):
    g = max(d for d in range(1, min(w, ln) + 1) if w % d == 0 and ln % d == 0)
    pts = {(x, y) for x in range(0, w + 1, g) for y in range(0, ln + 1, g)}
    return len(pts) * price
