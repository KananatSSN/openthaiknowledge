"""ข้อ 50 — x = 0 gives f(f(0)) = 4. Putting x = f(0): f(4) = f(f(f(0))) = 4 + f(0)(4 − f(f(0))) = 4 + 0 = 4.

4 is ``k``: f(f(x)) = k + x(k − f(x)). ``check`` reads the rule as equations between unknown values and follows them."""
PARAMS = {'k': 4}
ANSWER = 4
VARIANTS = [{'k': 1}, {'k': 7}, {'k': -3}]


def solve(k):
    return k


def check(k):
    # Let t = f(0). The rule at 0 gives f(t) = k; at t it gives f(k) = k + t(k − f(t)). Any t must lead to the same f(k),
    # and the rule at k, f(f(k)) = k + k(k − f(k)), must agree with it.
    out = set()
    for t in range(-10, 11):
        f = {0: t}
        f_t = k + 0 * (k - f[0])
        f_k = k + t * (k - f_t)
        if f_k == k:
            assert k + k * (k - f_k) == f_k
        out.add(f_k)
    return out.pop() if len(out) == 1 else None
