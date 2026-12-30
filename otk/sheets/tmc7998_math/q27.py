"""ข้อ 27 — 25a + 5b + c = 36c + 6b + a gives 24a = 35c + b: a = 3, b = 2, c = 2 and the number is 87.

``check`` writes every number in both bases; q is the 6."""
PARAMS = {'q': 6}
ANSWER = 87
VARIANTS = [{'q': 7}]


def solve(q=6):
    found = [25 * a + 5 * b + c for a in range(1, 5) for b in range(5) for c in range(1, 5) if 25 * a + 5 * b + c == c * q * q + b * q + a]
    return found[0] if len(found) == 1 else tuple(found)


def check(q=6):
    def digits(n, base):
        out = []
        while n:
            n, d = divmod(n, base)
            out.append(d)
        return out
    found = [n for n in range(25, 125) if digits(n, 5) == digits(n, q)[::-1]]
    return found[0] if len(found) == 1 else tuple(found)

