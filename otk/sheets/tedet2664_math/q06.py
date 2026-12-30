"""ข้อ 6 — Only the rope is shared into parts of 5. The answer is the option number.

``check`` compares the results with 9; o lists the operation of each story."""
PARAMS = {'o': ('-', '*', '*', '/', '+')}
ANSWER = 4
VARIANTS = [{'o': ('-', '/', '*', '*', '+')}]


def solve(o=('-', '*', '*', '/', '+')):
    return o.index('/') + 1


def check(o=('-', '*', '*', '/', '+')):
    result = {'-': 45 - 5, '*': 45 * 5, '/': 45 // 5, '+': 45 + 5}
    return next(k for k, x in enumerate(o, 1) if 5 * result[x] == 45)

