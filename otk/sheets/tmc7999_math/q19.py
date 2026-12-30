"""ข้อ 19 — 49a + 7b + c = 81c + 9b + a gives 24a = 40c + b, so 8 divides b and b = 0 (503₇ = 305₉ = 248).

``check`` compares the two ways of writing for every number; p and q are the bases."""
PARAMS = {'p': 7, 'q': 9}
ANSWER = 0
VARIANTS = [{'p': 6, 'q': 8}, {'p': 6, 'q': 9}]


def solve(p=7, q=9):
    found = {b for a in range(1, p) for b in range(p) for c in range(1, p) if a * p * p + b * p + c == c * q * q + b * q + a}
    return found.pop() if len(found) == 1 else tuple(sorted(found))


def check(p=7, q=9):
    def digits(n, base):
        out = []
        while n:
            n, d = divmod(n, base)
            out.append(d)
        return out
    found = {digits(n, p)[1] for n in range(p * p, p ** 3) if digits(n, p) == digits(n, q)[::-1]}
    return found.pop() if len(found) == 1 else tuple(sorted(found))

