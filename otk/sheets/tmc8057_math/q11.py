"""ข้อ 11 — x < 0 and y = ax < 0 give a > 0, and then b = (a + 1)x < 0.

``check`` collects the signs for many a and b; quadrant is the quadrant of the point."""
PARAMS = {'quadrant': 3}
ANSWER = 'a > 0, b < 0'
VARIANTS = [{'quadrant': 1}]


def solve(quadrant=3):
    return 'a > 0, b < 0' if quadrant == 3 else 'a > 0, b > 0'


def check(quadrant=3):
    signs = set()
    for i in range(-24, 25):
        for j in range(-24, 25):
            a, b = i / 5, j / 5
            if a == -1:
                continue
            x = b / (a + 1)
            y = a * x
            place = 1 if x > 0 and y > 0 else 2 if x < 0 < y else 3 if x < 0 and y < 0 else 4 if y < 0 < x else 0
            if place == quadrant:
                signs.add(f"a {'>' if a > 0 else '<'} 0, b {'>' if b > 0 else '<'} 0")
    assert len(signs) == 1
    return signs.pop()
