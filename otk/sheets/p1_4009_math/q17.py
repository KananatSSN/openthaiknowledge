"""ข้อ 17 — in 65 the underlined 5 is the right-hand digit: the ones place (option 3).

The underlined digit is in place 10^k (0 = ones). The answer is the place's name. ``check`` counts digits from the right of the digit string."""

PARAMS = {'n': 65, 'k': 0}
ANSWER = "หน่วย"
VARIANTS = [{'k': 1}, {'n': 105, 'k': 2}, {'n': 47}]


def solve(n=65, k=0):
    return ['หน่วย', 'สิบ', 'ร้อย'][k] if n // 10 ** k else None


def check(n=65, k=0):
    s = str(n)
    return {1: 'หน่วย', 2: 'สิบ', 3: 'ร้อย'}[k + 1] if k < len(s) else None
