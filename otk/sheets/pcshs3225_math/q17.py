"""ข้อ 2.2 — over every choice of +, −, ×, ÷ and bracketing of 2 □ 3 □ 4 □ 5, the largest two-digit result is 70 = 2 × (3 + 4) × 5.

The answer is the largest two-digit whole result. ``solve`` splits the sequence recursively; ``check`` builds every expression as text
in reverse Polish form."""

from fractions import Fraction

PARAMS = {'nums': (2, 3, 4, 5)}
ANSWER = 70
VARIANTS = [{'nums': (1, 2, 3, 4)}, {'nums': (3, 4, 5, 6)}, {'nums': (2, 2, 3, 3)}]


def solve(nums=(2, 3, 4, 5)):
    from functools import lru_cache
    ns = tuple(Fraction(x) for x in nums)

    @lru_cache(maxsize=None)
    def vals(i, j):
        if i == j:
            return {ns[i]}
        out = set()
        for k in range(i, j):
            for a in vals(i, k):
                for b in vals(k + 1, j):
                    out |= {a + b, a - b, a * b}
                    if b != 0:
                        out.add(a / b)
        return frozenset(out)

    good = [v for v in vals(0, len(ns) - 1) if v.denominator == 1 and 10 <= v <= 99]
    return int(max(good)) if good else None


def check(nums=(2, 3, 4, 5)):
    from itertools import product
    best = None
    n = len(nums)
    # every postfix order: operands in order, operators placed so the stack never underflows
    def shapes(k, depth, used):
        if used == n and depth == 1:
            yield ()
            return
        if used < n:
            for rest in shapes(k, depth + 1, used + 1):
                yield ("n",) + rest
        if depth >= 2:
            for rest in shapes(k, depth - 1, used):
                yield ("o",) + rest
    for shape in shapes(0, 0, 0):
        for ops in product("+-*/", repeat=n - 1):
            st, oi, ni, ok = [], 0, 0, True
            for t in shape:
                if t == "n":
                    st.append(Fraction(nums[ni]))
                    ni += 1
                else:
                    b, a = st.pop(), st.pop()
                    o = ops[oi]
                    oi += 1
                    if o == "/" and b == 0:
                        ok = False
                        break
                    st.append(a + b if o == "+" else a - b if o == "-" else a * b if o == "*" else a / b)
            if ok and st[0].denominator == 1 and 10 <= st[0] <= 99:
                best = max(best or 0, int(st[0]))
    return best
