"""ข้อ 22 — Khao has at most 282, so Tony has 272 and Tim at most 271.

``check`` tries all numbers; a is the 283."""
PARAMS = {'a': 283}
ANSWER = 271
VARIANTS = [{'a': 284}]


def solve(a=283):
    khao = a - 1
    tony = next(v for v in range(292, 201, -10) if v < khao)
    return tony - 1


def check(a=283):
    best = None
    for khao in range(280, 290):
        for d in range(10):
            for tim in range(268, 300):
                if a > khao > 202 + 10 * d > tim > 267:
                    best = tim if best is None else max(best, tim)
    return best

