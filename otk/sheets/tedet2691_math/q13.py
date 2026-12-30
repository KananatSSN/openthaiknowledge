"""ข้อ 13 — 5,200 ÷ 8.

``check`` halves three times; v is the volume in litres and millilitres."""
PARAMS = {'v': (5, 200)}
ANSWER = 650
VARIANTS = [{'v': (6, 400)}]


def solve(v=(5, 200)):
    return (1000 * v[0] + v[1]) // 8


def check(v=(5, 200)):
    rest = v[0] * 1000 + v[1]
    for _ in range(3):
        assert rest % 2 == 0
        rest //= 2
    return rest

