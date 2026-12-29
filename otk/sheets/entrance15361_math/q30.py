"""ข้อ 30 — hundreds digit from 2 on, a different even units digit, and any of the six digits in the middle.

``check`` lists the numbers."""
PARAMS = {'top': 5, 'least': 2}
ANSWER = 60
VARIANTS = [{'least': 3}, {'top': 6}]


def solve(top=5, least=2):
    evens = top // 2 + 1
    return (top + 1) * sum(evens - (h % 2 == 0) for h in range(least, top + 1))


def check(top=5, least=2):
    return sum(all(int(d) <= top for d in str(n)) and str(n)[0] != str(n)[2] for n in range(100 * least, 1000, 2))
