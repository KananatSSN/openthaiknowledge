"""ข้อ 14 — Up by 4 and then reflected in the y-axis: (−4, −3) → (−4, 1) → (4, 1), (−1, −1) → (1, 3). The answer is the option number.

``check`` moves the points as complex numbers; b is the image."""
PARAMS = {'b': ((1, 1), (4, 1), (1, 3))}
ANSWER = 3
VARIANTS = [{'b': ((1, 1), (1, 3), (4, 3))}]


def solve(b=((1, 1), (4, 1), (1, 3))):
    a = ((-4, -3), (-1, -3), (-1, -1))
    moves = [lambda x, y: (x + 2, -y), lambda x, y: (-x, -y), lambda x, y: (-x, y + 4), lambda x, y: (-x, -y)]
    good = [k for k, f in enumerate(moves, 1) if {f(*p) for p in a} == set(b)]
    return good[0] if len(good) == 1 else tuple(good)


def check(b=((1, 1), (4, 1), (1, 3))):
    a, want = [-4 - 3j, -1 - 3j, -1 - 1j], {complex(*p) for p in b}
    images = [{z.conjugate() + 2 for z in a}, {(-z.conjugate()).conjugate() for z in a}, {-(z + 4j).conjugate() for z in a}, {z * 1j * 1j for z in a}]
    good = [k for k, s in enumerate(images, 1) if s == want]
    return good[0] if len(good) == 1 else tuple(good)

