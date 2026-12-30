"""ข้อ 15 — 59.5 kg are left, so 57 kg. The answer is the option number.

``check`` sends each person in; o lists the weights and g is the load 540,500 g."""
PARAMS = {'g': 540500, 'o': (65, 53, 60, 55, 57)}
ANSWER = 5
VARIANTS = [{'g': 536500, 'o': (65, 53, 60, 55, 57)}]


def solve(g=540500, o=(65, 53, 60, 55, 57)):
    return o.index(max(w for w in o if g + 1000 * w <= 600000)) + 1


def check(g=540500, o=(65, 53, 60, 55, 57)):
    room = 600000 - g
    free = [room - 1000 * w for w in o]
    return free.index(min(v for v in free if v >= 0)) + 1

