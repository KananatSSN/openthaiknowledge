"""ข้อ 15 — B is A turned by 180°, which options 1, 2 and 3 all do; option 4 gives (−4, −1), (−2, −1), (−4, −3). The answer is the option number.

``check`` moves the points as complex numbers; b is the image."""
PARAMS = {'b': ((-2, -1), (-4, -1), (-2, -3))}
ANSWER = 4
VARIANTS = [{'b': ((-4, -1), (-2, -1), (-4, -3))}]


def solve(b=((-2, -1), (-4, -1), (-2, -3))):
    a = ((2, 1), (4, 1), (2, 3))
    moves = [lambda x, y: (-x, -y)] * 3 + [lambda x, y: (x - 6, -y)]
    bad = [k for k, f in enumerate(moves, 1) if {f(*p) for p in a} != set(b)]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(b=((-2, -1), (-4, -1), (-2, -3))):
    a, want = [2 + 1j, 4 + 1j, 2 + 3j], {complex(*p) for p in b}
    images = [{z * 1j * 1j for z in a}, {(-z.conjugate()).conjugate() for z in a}, {-(z.conjugate()).conjugate() for z in a}, {(z - 6).conjugate() for z in a}]
    bad = [k for k, s in enumerate(images, 1) if s != want]
    return bad[0] if len(bad) == 1 else tuple(bad)

