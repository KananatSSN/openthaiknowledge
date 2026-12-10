"""ข้อ 18 — powers of 2024 end 4, 6, 4, 6, …: 1012 fours and 1011 sixes end in 4; powers of 2567 end 7, 9, 3, 1, so 641 full cycles
(each ending in 0) and 7 + 9 end in 6. The product ends in 4.

The answer is the units digit. ``solve`` uses the cycles; ``check`` sums the powers mod 10."""

PARAMS = {'a': 2024, 'ea': 2023, 'b': 2567, 'eb': 2566}
ANSWER = 4
VARIANTS = [{'ea': 10}, {'eb': 7}, {'b': 2563}]


def solve(a=2024, ea=2023, b=2567, eb=2566):
    def tail(x, e):
        cyc, d = [], x % 10
        while d not in cyc:
            cyc.append(d)
            d = d * x % 10
        start = cyc.index(d)
        pre, loop = cyc[:start], cyc[start:]
        s = sum(pre[: e])
        rest = max(0, e - len(pre))
        s += rest // len(loop) * sum(loop) + sum(loop[: rest % len(loop)])
        return s % 10

    return tail(a, ea) * tail(b, eb) % 10


def check(a=2024, ea=2023, b=2567, eb=2566):
    s1 = sum(pow(a, k, 10) for k in range(1, ea + 1))
    s2 = sum(pow(b, k, 10) for k in range(1, eb + 1))
    return s1 * s2 % 10
