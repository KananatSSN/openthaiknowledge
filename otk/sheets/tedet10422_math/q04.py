"""ข้อ 4 — Five gaps.

``check`` puts the trees on a line; a and b are the two trees."""
PARAMS = {'a': 4, 'b': 9}
ANSWER = 915
VARIANTS = [{'a': 5, 'b': 9}]


def solve(a=4, b=9):
    return (b - a) * 183


def check(a=4, b=9):
    place = [0]
    for _ in range(8):
        place.append(place[-1] + 183)
    return place[b - 1] - place[a - 1]

