"""ข้อ 4 — 89959 rounds to 90000 both ways; 89599 gives 89600 and 90059 gives 90100. The answer is the number.

``check`` looks for the nearest hundred and thousand; b is the second number."""
PARAMS = {'b': 89959}
ANSWER = 89959
VARIANTS = [{'b': 89899}]


def solve(b=89959):
    return next((v for v in (89599, b, 90059, 90599) if 89950 <= v < 90050), None)


def check(b=89959):
    def near(v, s):
        return min(range(80000, 100001, s), key=lambda k: abs(k - v))
    return next((v for v in (89599, b, 90059, 90599) if near(v, 100) == near(v, 1000) == 90000), None)

