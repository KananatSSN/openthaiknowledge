"""ข้อ 16 — The face can go on the edges 1, 2, 3 and 8.

``check`` folds the net and looks for the edges of the prism that are bordered only once; h lists the numbers of the second hexagon from its upper left side clockwise."""
from math import prod

PARAMS = {'h': (7, 8, 9, 10, 11)}
ANSWER = 48
VARIANTS = [{'h': (11, 10, 9, 8, 7)}]


def solve(h=(7, 8, 9, 10, 11)):
    # which face of the prism lies beyond each edge where a rectangle fits; the second hexagon is a mirror image
    beyond = {2: 'NW', 16: 'SW', 1: 'NW', 18: 'SE', 3: 'NW', 5: 'E', 6: 'NE', 12: 'SE', 13: 'E', 15: 'SW'}
    beyond.update(zip(h, ('NE', 'NW', 'W', 'SW', 'SE')))
    missing = {'NW', 'NE', 'E', 'SE', 'SW', 'W'} - {'W', 'SW', 'NE', 'E', 'SE'}
    return prod(k for k, face in beyond.items() if face in missing)


def check(h=(7, 8, 9, 10, 11)):
    # b and t: edges of the two hexagons, u: edges between them, numbered clockwise from the upper left
    fold = {1: 'u0', 2: 'b0', 3: 'u1', 4: 't1', 5: 'u2', 6: 'u2', 12: 'u3', 13: 'u3', 14: 't3', 15: 'u4', 16: 'b4', 17: 'b4', 18: 'u4', 19: 't4', 20: 't5'}
    for k, edge in zip(h, ('t1', 't0', 't5', 't4', 't3')):
        fold[k] = edge
    places = list(fold.values())
    p = 1
    for k, edge in fold.items():
        if places.count(edge) == 1:
            p *= k
    return p

