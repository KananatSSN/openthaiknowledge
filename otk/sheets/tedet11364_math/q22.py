"""ข้อ 22 — The die rolls 24 times along the spiral.

``check`` turns the die with vectors; w is the way of the arrow."""
PARAMS = {'w': 'RRRRDDDDLLLLUUURRRDDLLUR'}
ANSWER = 6
VARIANTS = [{'w': 'RRDDLLUR'}]


def solve(w='RRRRDDDDLLLLUUURRRDDLLUR'):
    top, north, east = 5, 1, 4                   # south is 6
    for m in w:
        if m == 'R':
            top, east = 7 - east, top
        elif m == 'L':
            top, east = east, 7 - top
        elif m == 'D':
            top, north = north, 7 - top
        else:
            top, north = 7 - north, top
    return top


def check(w='RRRRDDDDLLLLUUURRRDDLLUR'):
    faces = {(0, 0, 1): 5, (0, 0, -1): 2, (0, -1, 0): 6, (0, 1, 0): 1, (1, 0, 0): 4, (-1, 0, 0): 3}
    turn = {'R': lambda x, y, z: (z, y, -x), 'L': lambda x, y, z: (-z, y, x), 'U': lambda x, y, z: (x, z, -y), 'D': lambda x, y, z: (x, -z, y)}
    for m in w:
        faces = {turn[m](*v): n for v, n in faces.items()}
    return faces[0, 0, 1]

