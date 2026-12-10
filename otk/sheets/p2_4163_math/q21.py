"""ข้อ 21 — Friday has the most pictures (8), so sold the most cakes.

The pictograph is {day: pictures}, each picture `per` cakes. The answer is the day with the most. ``check`` compares each day with every other."""

PARAMS = {'pics': {'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}}
ANSWER = "ศุกร์"
VARIANTS = [{'pics': {'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 9, 'ศุกร์': 8}}, {'pics': {'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 2}}, {'pics': {'จันทร์': 9, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}}]


def solve(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}):
    best = max(pics.values())
    hits = [d for d, v in pics.items() if v == best]
    return hits[0] if len(hits) == 1 else None


def check(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}):
    for d, v in pics.items():
        if all(v > w for e, w in pics.items() if e != d):
            return d
    return None
