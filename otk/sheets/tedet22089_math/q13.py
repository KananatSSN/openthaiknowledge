"""ข้อ 13 — The line turns by the four angles from the direction of AB to 82° against CD.

``check`` adds up directions; e is the last angle."""
PARAMS = {'e': 82}
ANSWER = 82
VARIANTS = [{'e': 75}]


def solve(e=82):
    return e


def check(e=82):
    heading = 0                        # along AB; the last turn is found from the angle with CD
    for turn in (17, 13, 20):
        heading += turn
    last = next(d for d in range(1, 90) if 180 - (180 - heading - d) == e)
    return 17 + 13 + 20 + last

