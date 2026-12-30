"""ข้อ 11 — From above three cells, from the side two cells one on the other, from the front the L-shape: all three are right. The answer is the option number.

``check`` builds the views from cubes; tall is the place of the extra cube."""
PARAMS = {'tall': 0}
ANSWER = 1
VARIANTS = [{'tall': 2}]


def solve(tall=0):
    return 1 if tall == 0 else 2


def check(tall=0):
    cubes = {(0, 0), (1, 0), (2, 0), (tall, 1)}                 # place and height, one row deep
    top = {x for x, _ in cubes} == {0, 1, 2}
    side = {z for _, z in cubes} == {0, 1}
    front = cubes == {(0, 0), (1, 0), (2, 0), (0, 1)}
    return {(True, True, True): 1, (True, True, False): 2, (True, False, True): 3, (False, True, True): 4}[top, side, front]

