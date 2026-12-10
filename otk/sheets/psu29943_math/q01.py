"""ข้อ 1 — the triangle's side from its right vertex R up to the top T makes 140° with the right-hand line, so T→R heads 140° − 180°;
the equilateral angle (60°) and the given 35° turn the heading to T→P, and x, between the left-hand line and PT, is
180° − 140° + 60° + 35° = 135°.

The answer is x. ``solve`` adds the turns; ``check`` walks direction vectors and measures the angle with the parallels."""

PARAMS = {'r': 140.0, 'a': 35.0}
ANSWER = 135.0
VARIANTS = [{'r': 150.0}, {'a': 25.0}, {'r': 130.0, 'a': 40.0}]
TOL = 1e-9
NOTE = "Read from the figure: x at P between the left line and PT, 35° at T between PT and the triangle's left side, 140° at R."


def solve(r=140.0, a=35.0):
    return 180 - r + 60 + a


def check(r=140.0, a=35.0):
    import math
    h_tr = r + 180                                   # heading T→R
    h_tl = h_tr - 60                                 # T→L, the side going down on the left
    h_tp = h_tl - a                                  # T→P
    d = (math.cos(math.radians(h_tp + 180)), math.sin(math.radians(h_tp + 180)))   # P→T
    return math.degrees(math.acos(-d[0]))            # against the left-hand line (heading 180°)
