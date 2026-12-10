"""ข้อ 1.6 — 2/7 = 0.(285714) and 5/13 = 0.(384615); place 2023 of the first is 2 and place 2024 of the second is 8: 10.

The answer is m + n. ``check`` runs long division."""

PARAMS = {'f1': (2, 7, 2023), 'f2': (5, 13, 2024)}
ANSWER = 10
VARIANTS = [{'f1': (3, 7, 2023)}, {'f2': (5, 13, 2025)}, {'f1': (1, 3, 100)}]


def solve(f1=(2, 7, 2023), f2=(5, 13, 2024)):
    def digit(p, q, k):
        rems, digits = {}, []
        r = p % q
        while r not in rems:
            rems[r] = len(digits)
            digits.append(r * 10 // q)
            r = r * 10 % q
        st = rems[r]
        if k <= st:
            return digits[k - 1]
        cyc = digits[st:]
        return cyc[(k - st - 1) % len(cyc)]
    return digit(*f1) + digit(*f2)


def check(f1=(2, 7, 2023), f2=(5, 13, 2024)):
    def digit(p, q, k):
        r = p % q
        d = 0
        for _ in range(k):
            r *= 10
            d = r // q
            r %= q
        return d
    return digit(*f1) + digit(*f2)
