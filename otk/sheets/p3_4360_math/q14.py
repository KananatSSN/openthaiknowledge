"""ข้อ 14 — course B is 18,500 − 3,800 = 14,700 baht, so both cost 18,500 + 14,700 = 33,200 baht (option 3).

The answer is a + (a − cheaper). ``check`` prices each course separately and adds."""

PARAMS = {'a': 18500, 'cheaper': 3800}
ANSWER = 33200
VARIANTS = [{'cheaper': 2500}, {'a': 21000}, {'a': 4500, 'cheaper': 1250}]


def solve(a=18500, cheaper=3800):
    return 2 * a - cheaper


def check(a=18500, cheaper=3800):
    b = a
    for _ in range(cheaper):
        b -= 1
    return a + b
