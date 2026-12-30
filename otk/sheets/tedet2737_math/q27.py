"""ข้อ 27 — 12, 15 and 18.

``check`` places only the squares larger than 1; n is the side of the paper."""
PARAMS = {'n': 5}
ANSWER = 45
VARIANTS = [{'n': 4}]


def solve(n=5):
    def cut(full, memo):
        if full == (1 << n * n) - 1:
            return {0}
        if full not in memo:
            k = next(i for i in range(n * n) if not full >> i & 1)
            r, c = divmod(k, n)
            out = set()
            for s in range(1, n - max(r, c) + 1):
                block = sum(1 << (r + i) * n + c + j for i in range(s) for j in range(s))
                if not block & full:
                    out |= {x + 1 for x in cut(full | block, memo)}
            memo[full] = out
        return memo[full]


    return sum(set(range(10, 20)) - cut(0, {}))


def check(n=5):
    now, counts = {frozenset()}, set()
    while now:
        counts |= {n * n - sum(s * s - 1 for _, _, s in p) for p in now}
        more = set()
        for p in now:
            for s in range(2, n + 1):
                for r in range(n - s + 1):
                    for c in range(n - s + 1):
                        if all(r + s <= a or a + t <= r or c + s <= b or b + t <= c for a, b, t in p):
                            more.add(p | {(r, c, s)})
        now = more
    return sum(k for k in range(10, 20) if k not in counts)

