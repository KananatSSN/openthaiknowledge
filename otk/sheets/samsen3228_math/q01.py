"""ข้อ 1 — the largest cube fitting exactly has side ห.ร.ม.(45, 75, 30) = 15 cm: 3 × 5 × 2 = 30 boxes.

The answer is the number of boxes. ``check`` tries cube sides from the largest down."""

PARAMS = {'dims': (45, 75, 30)}
ANSWER = 30
VARIANTS = [{'dims': (40, 60, 20)}, {'dims': (36, 48, 60)}, {'dims': (21, 35, 49)}]


def solve(dims=(45, 75, 30)):
    import math
    g = math.gcd(*dims)
    return (dims[0] // g) * (dims[1] // g) * (dims[2] // g)


def check(dims=(45, 75, 30)):
    s = next(s for s in range(min(dims), 0, -1) if all(d % s == 0 for d in dims))
    return dims[0] * dims[1] * dims[2] // s ** 3
