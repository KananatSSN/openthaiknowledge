"""ข้อ 10 — the same sheet cut into fewer squares gives bigger squares: 4 (เลโอ) are the biggest, then 9 (อาชิ) (option 4).

The answer is the person whose pieces are the k-th largest. ``check`` compares piece areas as fractions of a sheet."""

PARAMS = {'pieces': {'ไอซ่า': 16, 'เลโอ': 4, 'มากิ': 25, 'อาชิ': 9}, 'k': 2}
ANSWER = "อาชิ"
VARIANTS = [{'k': 1}, {'k': 3}, {'pieces': {'ไอซ่า': 16, 'เลโอ': 36, 'มากิ': 25, 'อาชิ': 9}}]


def solve(pieces={'ไอซ่า': 16, 'เลโอ': 4, 'มากิ': 25, 'อาชิ': 9}, k=2):
    order = sorted(pieces, key=lambda p: pieces[p])
    return order[k - 1]


def check(pieces={'ไอซ่า': 16, 'เลโอ': 4, 'มากิ': 25, 'อาชิ': 9}, k=2):
    from fractions import Fraction
    order = sorted(pieces, key=lambda p: Fraction(1, pieces[p]), reverse=True)
    return order[k - 1]
