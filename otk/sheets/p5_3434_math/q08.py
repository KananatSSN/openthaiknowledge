"""ข้อ 8 — 33 house numbers from 1 to 150 contain the digit 4 (option 2).

The answer is how many of 1…n contain digit d. ``solve`` checks digit strings; ``check`` peels digits off arithmetically."""

PARAMS = {'n': 150, 'd': 4}
ANSWER = 33
VARIANTS = [{'n': 200}, {'d': 7}, {'n': 99, 'd': 1}]


def solve(n=150, d=4):
    return sum(1 for k in range(1, n + 1) if str(d) in str(k))


def check(n=150, d=4):
    t = 0
    for k in range(1, n + 1):
        x = k
        while x:
            if x % 10 == d:
                t += 1
                break
            x //= 10
    return t
