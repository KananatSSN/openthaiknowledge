"""ข้อ 14 — The terms are (−1)ⁿ·3n/(n + 2): the eighth is 24/10.

``check`` writes the ten terms down and looks for each option."""
PARAMS = {'n': 8}                               # the term the option stands for
ANSWER = '24/10'
VARIANTS = [{'n': 9}]                           # −27/11
OPTIONS = ('−24/11', '−24/10', '24/10', '24/11', '27/11')


def solve(n=8):
    text = ('−' if n % 2 else '') + f'{3 * n}/{n + 2}'
    return text if text in OPTIONS else 'ไม่มี'


def check(n=8):
    terms = [('' if k % 2 else '−') + f'{3 + 3 * k}/{3 + k}' for k in range(10)]
    assert terms[:2] == ['−3/3', '6/4'] and terms[-1] == '30/12'
    found = [t for t in OPTIONS if t in terms]
    return found[0] if terms[n - 1] in found else 'ไม่มี'
