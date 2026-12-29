"""ข้อ 29 — With the origin at A and the axes along AB and AC every point of S has x ≥ 0 and y ≥ 0. The set in 2 is a rectangle, not the triangle. (The key has 2.)
Any pair of axes names every point, so 1, 4 and 5 are wrong.

``check`` places a triangle on several pairs of axes."""
from math import cos, sin

PARAMS = {'shape': 'triangle'}                  # S is the inside of the triangle, or of the rectangle on AB and AC
ANSWER = '3'
VARIANTS = [{'shape': 'rectangle'}]


def solve(shape='triangle'):
    return '3' if shape == 'triangle' else '2, 3'


def check(shape='triangle'):
    a, b = 4, 3
    S = [(i / 4, j / 4) for i in range(17) for j in range(13) if shape == 'rectangle' or i / 4 / a + j / 4 / b <= 1]
    box = [(i / 4, j / 4) for i in range(17) for j in range(13)]
    frames = [[(cos(t) * x - sin(t) * y + u, sin(t) * x + cos(t) * y + v) for x, y in S] for t, u, v in ((0, 0, 0), (0.7, 2, -5), (0, -9, -9))]
    works = [len({(round(x, 6), round(y, 6)) for x, y in f}) == len(S) for f in frames]     # each point has its own pair
    t = (works == [True, False, False], frames[0] == box, any(all(x >= 0 and y >= 0 for x, y in f) for f in frames),
         works == [True, False, False], not any(works))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
