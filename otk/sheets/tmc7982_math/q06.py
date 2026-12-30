"""ข้อ 6 — 9!/2 rows of the other signs and C(10, 3) · 3 places for A, I, A: x = 18 · 10!.

``check`` counts rows letter by letter with the letters left; the word is the parameter."""
from functools import lru_cache
from math import comb, factorial

PARAMS = {'word': 'TMCTHAILAND8'}
ANSWER = 18
VARIANTS = [{'word': 'TMCTHILAND88'}]


def solve(word='TMCTHAILAND8'):
    vowels = [c for c in word if c in 'AEIOU']
    rest = [c for c in word if c not in 'AEIOU']

    def rows(letters):
        out = factorial(len(letters))
        for c in set(letters):
            out //= factorial(letters.count(c))
        return out
    return rows(rest) * comb(len(rest) + 1, len(vowels)) * rows(vowels) / factorial(10)


def check(word='TMCTHAILAND8'):
    kinds = sorted(set(word))

    @lru_cache(maxsize=None)
    def count(left, after_vowel):
        if not any(left):
            return 1
        total = 0
        for k, n in enumerate(left):
            vowel = kinds[k] in 'AEIOU'
            if n and not (vowel and after_vowel):
                total += count(left[:k] + (n - 1,) + left[k + 1:], vowel)
        return total
    return count(tuple(word.count(c) for c in kinds), False) / factorial(10)
