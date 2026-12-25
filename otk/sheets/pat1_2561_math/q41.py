"""ข้อ 41 — b = 10 leaves a + 3c = 12 with c even and c < a < 10, so c = 2, a = 6 and 4a + 5b + 6c = 86.

``total`` is a + 2b + 3c and b is a multiple of ``step``. The answer is the value, or the tuple of values when
several triples fit. ``solve`` takes a from b and c; ``check`` runs through every triple."""
PARAMS = {'total': 32, 'step': 10}
ANSWER = 86
VARIANTS = [{'total': 40}, {'total': 50}, {'step': 5}, {'total': 61, 'step': 7}]


def pack(values):
    values = sorted(set(values))
    return values[0] if len(values) == 1 else tuple(values)


def solve(total, step):
    out = []
    for b in range(step, total // 2 + 1, step):
        for c in range(0, (total - 2 * b) // 3 + 1, 2):
            a = total - 2 * b - 3 * c
            if c < a < b:
                out.append(4 * a + 5 * b + 6 * c)
    return pack(out)


def check(total, step):
    R = range(total + 1)
    return pack(4 * a + 5 * b + 6 * c for a in R for b in R if b % step == 0 and a < b
                for c in range(a) if c % 2 == 0 and a + 2 * b + 3 * c == total)
