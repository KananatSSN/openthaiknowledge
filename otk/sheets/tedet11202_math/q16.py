"""ข้อ 16 — 418 = 2 · 11 · 19 gives 6, 15 and 24. The answer is the option number.

``check`` takes the numbers of the letters away and multiplies; o lists the words."""
PARAMS = {'o': ['FOX', 'GYM', 'PIG', 'RED', 'FIT']}
ANSWER = 1
VARIANTS = [{'o': ['GYM', 'PIG', 'RED', 'FIT', 'FOX']}]


def solve(o=['FOX', 'GYM', 'PIG', 'RED', 'FIT']):
    d, n, p = [], 418, 2
    while n > 1:
        if n % p:
            p += 1
        else:
            n //= p
            d.append(p)
    return o.index(''.join(chr(64 + a + b) for a, b in zip((4, 4, 5), d))) + 1


def check(o=['FOX', 'GYM', 'PIG', 'RED', 'FIT']):
    for k, word in enumerate(o, 1):
        x, y, z = (ord(c) - 64 - a for c, a in zip(word, (4, 4, 5)))
        if 1 < x < y < z and x * y * z == 418:
            return k

