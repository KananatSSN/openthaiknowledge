"""ข้อ 26 — 49A + 7B + C = 81C + 9B + A gives 24A = 40C + B, so B = 0, A = 5, C = 3 and x = 248.

``check`` writes every number in both bases; p and q are the bases."""
PARAMS = {'p': 7, 'q': 9}
ANSWER = 248
VARIANTS = [{'p': 6, 'q': 9}, {'p': 7, 'q': 10}]


def solve(p=7, q=9):
    found = [a * p * p + b * p + c for a in range(1, p) for b in range(p) for c in range(1, p)
             if a * p * p + b * p + c == c * q * q + b * q + a]
    return found[0] if len(found) == 1 else tuple(sorted(found))


def check(p=7, q=9):
    def digits(n, base):
        out = []
        while n:
            n, d = divmod(n, base)
            out.append(d)
        return out
    found = [n for n in range(p * p, p ** 3) if digits(n, p) == digits(n, q)[::-1]]
    return found[0] if len(found) == 1 else tuple(found)

