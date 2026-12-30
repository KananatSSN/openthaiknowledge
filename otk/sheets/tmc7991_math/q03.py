"""ข้อ 3 — t is true, m is false (2021 = 43 · 47) and c is true, so (t ∧ c) ∨ (~m ∧ c) is true and the others are false.

``check`` finds the truth values by division; n is the 2021."""
PARAMS = {'n': 2021}
ANSWER = 'ง'
VARIANTS = [{'n': 2023}]


def solve(n=2021):
    return 'ก, ค, ง, จ' if n % 7 == 0 else 'ง'


def check(n=2021):
    t = all(5 % d for d in range(2, 5))
    m = n % 7 == 0
    c = next(k for k in range(1, 100) if k % 5 == 0 and k % 7 == 0) == 35
    good = ((t and m) or not c, not t and (not m and c), not t or (m and c), (t and c) or (not m and c), t and m and c)
    return ', '.join(k for k, ok in zip('กขคงจ', good) if ok)
