"""ข้อ 6 — each square takes 4 × 8.2 = 32.8 cm; 375 cm makes 11 squares (360.8) with 14.2 cm left (option 4).

The answer is (squares, leftover cm). Lengths are in millimetres. ``check`` cuts one square at a time."""

PARAMS = {'wire': 3750, 'side': 82}
ANSWER = (11, 14.2)
VARIANTS = [{'side': 75}, {'wire': 5000}, {'wire': 2000, 'side': 50}]


def solve(wire=3750, side=82):
    n, r = divmod(wire, 4 * side)
    return (n, r / 10)


def check(wire=3750, side=82):
    left, n = wire, 0
    while left >= 4 * side:
        left -= 4 * side
        n += 1
    return (n, left / 10)
