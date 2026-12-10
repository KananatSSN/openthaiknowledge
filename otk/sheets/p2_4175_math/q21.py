"""ข้อ 21 — Monday 6, Tuesday 5 and Wednesday 4 pictures at 5 cups a picture: (6 + 5 + 4) × 5 = 75 cups.

The answer is the cups sold on the given days. ``check`` counts cups picture by picture."""

PARAMS = {'pics': {'จันทร์': 6, 'อังคาร': 5, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 8}, 'per': 5, 'days': ['จันทร์', 'อังคาร', 'พุธ']}
ANSWER = 75
VARIANTS = [{'per': 4}, {'days': ['พฤหัสบดี', 'ศุกร์']}, {'per': 3, 'days': ['จันทร์', 'ศุกร์']}]
NOTE = 'The paper prints no answer for this written item; the answer recorded is derived by solve() and confirmed by check().'


def solve(pics={'จันทร์': 6, 'อังคาร': 5, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 8}, per=5, days=['จันทร์', 'อังคาร', 'พุธ']):
    return sum(pics[d] for d in days) * per


def check(pics={'จันทร์': 6, 'อังคาร': 5, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 8}, per=5, days=['จันทร์', 'อังคาร', 'พุธ']):
    t = 0
    for d in days:
        for _ in range(pics[d]):
            t += per
    return t
