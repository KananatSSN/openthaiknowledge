"""ข้อ 3 — As powers of 2 the exponents are 16, 16, 16, 16 and 12: the last value differs.

The answer is the option letter; ``check`` works the numbers out; b is the base in option D, last the base in option E."""
PARAMS = {'b': 4, 'last': 8}
ANSWER = 'E'
VARIANTS = [{'b': 8, 'last': 16}]


def solve(b=4, last=8):
    def two(n):
        return n.bit_length() - 1
    exps = [8 * 2, 4 * 4, 2 ** 2 ** 2, two(b) * 2 ** 3, two(last) * 2 ** 2]
    odd = [k for k, v in zip('ABCDE', exps) if exps.count(v) == 1]
    return odd[0] if len(odd) == 1 else tuple(odd)


def check(b=4, last=8):
    values = [256 ** 2, 16 ** 4, 2 ** (2 ** (2 ** 2)), b ** (2 ** 3), last ** (2 ** 2)]
    odd = [k for k, v in zip('ABCDE', values) if values.count(v) == 1]
    return odd[0] if len(odd) == 1 else tuple(odd)

