"""ข้อ 18 — a chord equal to the radius makes an equilateral triangle with the centre, so it subtends 60° (option 3).

The answer is the central angle for chord/radius ratio q. ``check`` places the chord in coordinates."""

PARAMS = {'q': 1}
ANSWER = 60
VARIANTS = [{'q': 2}, {'q': 1.4142135623730951}, {'q': 1.7320508075688772}]
TOL = 1e-3


def solve(q=1):
    import math
    v = math.degrees(2 * math.asin(q / 2))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(q=1):
    import math
    best = min((abs(math.dist((1, 0), (math.cos(math.radians(t / 100)), math.sin(math.radians(t / 100)))) - q), t / 100) for t in range(1, 18000))
    v = best[1]
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
