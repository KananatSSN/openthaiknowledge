"""ข้อ 24 — AB ∥ EF with the zigzag B–C–D–E: ∠ABC = 120°, ∠CDE = 40°, ∠DEF = 30°. BC makes 180° − 120° = 60° with the parallels and DE makes
30°, so CD makes 40° − 30° = 10°, and x = 60° + 10° = 70° (option 3).

The answer is x. ``solve`` adds the slopes; ``check`` walks the path heading by heading and searches x (in hundredths of a degree) for the
one that brings ED back at 30° to EF.
"""

PARAMS = {"B": 120.0, "D": 40.0, "E": 30.0}
ANSWER = 70.0
VARIANTS = [{"B": 130.0}, {"D": 50.0}, {"E": 20.0}]
TOL = 1e-6


def solve(B=120.0, D=40.0, E=30.0):
    return (180 - B) + (D - E)


def check(B=120.0, D=40.0, E=30.0):
    def norm(h):
        return (h + 180) % 360 - 180

    def miss(x):
        cb = 180 - B                              # heading of C→B (degrees anticlockwise from AB's direction)
        cd = cb - x                               # C→D turns x away from C→B
        de = cd + 180 + D                         # D→E turns D away from D→C
        ed = norm(de + 180)
        return abs(abs(ed) - E)

    best = min(range(1, 18000), key=lambda k: miss(k / 100))
    return best / 100
