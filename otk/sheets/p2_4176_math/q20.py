"""ข้อ 20 — the fewest pictures are Thursday's 4: 20 cupcakes (option 3).

The answer is the cupcakes on the day with the fewest. ``check`` counts cupcakes for each day and keeps the smallest."""

PARAMS = {'pics': {'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}, 'per': 5}
ANSWER = 20
VARIANTS = [{'per': 4}, {'pics': {'จันทร์': 2, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}}, {'pics': {'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 9, 'ศุกร์': 8}, 'per': 3}]


def solve(pics={'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}, per=5):
    return min(pics.values()) * per


def check(pics={'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}, per=5):
    best = None
    for p in pics.values():
        c = sum(per for _ in range(p))
        if best is None or c < best:
            best = c
    return best
