"""ข้อ 21 — Command 4 ends two steps to the right and two down. The answer is the option number.

``check`` turns the robot with complex numbers; o lists commands and places."""
PARAMS = {'o': (('1010', 'A'), ('0101', 'B'), ('010000', 'C'), ('01100110', 'D'), ('1001011001', 'E'))}
ANSWER = 4
VARIANTS = [{'o': (('01100110', 'D'), ('1010', 'A'), ('0101', 'B'), ('010000', 'C'), ('1001011001', 'E'))}]


PLACE = {'A': (-1, 1), 'B': (1, 1), 'C': (3, 0), 'D': (2, 0), 'E': (1, -2)}


def solve(o=(('1010', 'A'), ('0101', 'B'), ('010000', 'C'), ('01100110', 'D'), ('1001011001', 'E'))):
    bad = []
    for k, (code, name) in enumerate(o, 1):
        x, y, dx, dy = 0, 0, 0, -1
        for i in range(0, len(code), 2):
            if code[i:i + 2] == '01':
                dx, dy = -dy, dx
            elif code[i:i + 2] == '10':
                dx, dy = dy, -dx
            x, y = x + dx, y + dy
        if (x, y) != PLACE[name]:
            bad.append(k)
    return bad[0] if len(bad) == 1 else None


def check(o=(('1010', 'A'), ('0101', 'B'), ('010000', 'C'), ('01100110', 'D'), ('1001011001', 'E'))):
    for k, (code, name) in enumerate(o, 1):
        face, place = -1j, 0
        for a, b in zip(code[::2], code[1::2]):
            face *= {'00': 1, '01': 1j, '10': -1j}[a + b]
            place += face
        if place != complex(*PLACE[name]):
            return k

