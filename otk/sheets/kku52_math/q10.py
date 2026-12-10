"""ข้อ 10 — perimeter 12π: the square (side 3π) has 9π², the equilateral triangle (side 4π) 4√3π², the circle (radius 6) 36π: C > A > B.

The answer is the order, largest first. ``solve`` uses the formulas; ``check`` builds each shape's vertices (the circle as a
10 000-gon) and uses the shoelace formula."""

PARAMS = {'perim': 12.0}
ANSWER = "CAB"
VARIANTS = [{'perim': 4.0}, {'perim': 30.0}, {'perim': 1.0}]
NOTE = 'The perimeter is 12π; scaling by π does not change the order, so the parameter is the multiple of π.'


def solve(perim=12.0):
    import math
    v = {"A": (perim / 4) ** 2, "B": math.sqrt(3) / 4 * (perim / 3) ** 2, "C": math.pi * (perim / (2 * math.pi)) ** 2}
    return "".join(sorted(v, key=v.get, reverse=True))


def check(perim=12.0):
    import math

    def reg(n):
        side = perim / n
        R = side / (2 * math.sin(math.pi / n))
        pts = [(R * math.cos(2 * math.pi * k / n), R * math.sin(2 * math.pi * k / n)) for k in range(n)]
        return abs(sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(n))) / 2

    v = {"A": reg(4), "B": reg(3), "C": reg(10000)}
    return "".join(sorted(v, key=v.get, reverse=True))
