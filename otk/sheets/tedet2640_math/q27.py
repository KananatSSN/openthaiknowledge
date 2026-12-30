"""ข้อ 27 — The keys repeat after 14 and 1,000 = 71 · 14 + 6. The answer is the option number.

``check`` plays the keys one by one; n is the 1,000 and o lists the keys."""
PARAMS = {'n': 1000, 'o': (2, 3, 5, 6, 7)}
ANSWER = 4
VARIANTS = [{'n': 1003, 'o': (2, 3, 5, 6, 7)}]


def solve(n=1000, o=(2, 3, 5, 6, 7)):
    p = (n - 1) % 14 + 1
    key = p if p <= 8 else 16 - p
    return o.index(key if key < 8 else 1) + 1


def check(n=1000, o=(2, 3, 5, 6, 7)):
    key, step = 1, 1
    for _ in range(n - 1):
        if not 1 <= key + step <= 8:
            step = -step
        key += step
    return o.index(key) + 1

