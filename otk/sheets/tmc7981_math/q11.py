"""ข้อ 11 — 9 + 20 + 13 + 3 = 45.

``check`` looks the letters up in the alphabet; word holds the letters."""
PARAMS = {'word': 'itmc'}
ANSWER = 45
VARIANTS = [{'word': 'math'}]


def solve(word='itmc'):
    return sum(ord(ch) - 96 for ch in word)


def check(word='itmc'):
    order = 'abcdefghijklmnopqrstuvwxyz'
    return sum(1 + sum(a < ch for a in order) for ch in word)
