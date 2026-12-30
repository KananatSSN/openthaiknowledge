"""ข้อ 17 — 10.8 m less four overlaps of 0.2 m.

``check`` goes round strip after strip; v is the overlap in cm."""
PARAMS = {'v': 20}
ANSWER = 10
VARIANTS = [{'v': 45}]


def solve(v=20):
    return 4 * (270 - v) // 100


def check(v=20):
    place = 0
    for _ in range(4):
        place += 270                          # to the end of the strip
        place -= v                            # the next one starts here
    return place // 100

