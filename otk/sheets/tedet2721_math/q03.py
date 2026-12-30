"""ข้อ 3 — 21%, 25% and 22%.

``check`` compares the bottles at one litre; b lists volume and juice."""
PARAMS = {'b': ((200, 42), (400, 100), (1000, 220))}
ANSWER = 25
VARIANTS = [{'b': ((200, 42), (400, 80), (1000, 220))}]


def solve(b=((200, 42), (400, 100), (1000, 220))):
    return max(j * 100 // v for v, j in b)


def check(b=((200, 42), (400, 100), (1000, 220))):
    return max(j * (2000 // v) for v, j in b) / 20

