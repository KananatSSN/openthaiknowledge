"""ข้อ 26 — "abstemious" has 10 letters (s twice) and vowels a, e, i, o, u: 10!/2 words, of which 5!/2 · C(6, 5) · 5! keep the
vowels apart: 5 · 9! − 3 · 5!5! (option 1).

The answer is the count. ``check`` runs over the C(10, 5) vowel positions."""

PARAMS = {'word': 'abstemious'}
ANSWER = 1771200
VARIANTS = [{'word': 'education'}, {'word': 'sequoia'}, {'word': 'facetious'}]


def solve(word='abstemious'):
    from math import comb, factorial
    from collections import Counter
    vow = [ch for ch in word if ch in "aeiou"]
    con = [ch for ch in word if ch not in "aeiou"]
    def arr(xs):
        out = factorial(len(xs))
        for v in Counter(xs).values():
            out //= factorial(v)
        return out
    total = arr(list(word))
    apart = arr(con) * comb(len(con) + 1, len(vow)) * arr(vow) if len(vow) <= len(con) + 1 else 0
    return total - apart


def check(word='abstemious'):
    from itertools import combinations
    from math import factorial
    from collections import Counter

    def arr(xs):
        out = factorial(len(xs))
        for v in Counter(xs).values():
            out //= factorial(v)
        return out

    vow = [ch for ch in word if ch in "aeiou"]
    con = [ch for ch in word if ch not in "aeiou"]
    n = 0
    for pos in combinations(range(len(word)), len(vow)):
        if any(b - a == 1 for a, b in zip(pos, pos[1:])):
            n += arr(vow) * arr(con)
    return n
