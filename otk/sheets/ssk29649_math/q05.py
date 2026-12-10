"""ข้อ 1.5 — in 945.127 the 9 is in the hundreds, worth 9 × 10², not 9 × 10³ (statement 1 is false); the others hold.

The answer is the false statement. ``check`` reads digit places from the string."""

from fractions import Fraction

PARAMS = {'n': '945.127'}
ANSWER = 1
VARIANTS = [{'n': '9450.127'}, {'n': '945.172'}, {'n': '495.127'}]
NOTE = 'Variants move digits so other statements can fail.'


def solve(n='945.127'):
    whole, frac = n.split(".")
    place = {}
    for i, ch in enumerate(whole):
        place.setdefault(ch, Fraction(10) ** (len(whole) - 1 - i))
    for i, ch in enumerate(frac):
        place.setdefault(ch, Fraction(1, 10 ** (i + 1)))
    sts = [9 * place["9"] == 9 * 10 ** 3, 2 * place["2"] == Fraction(2, 100), place["4"] == 10, place["7"] == Fraction(1, 1000)]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)


def check(n='945.127'):
    x = Fraction(n)
    def place(d):
        for e in range(-4, 5):
            p = Fraction(10) ** e
            if int(x / p) % 10 == int(d):
                return p
        return None
    sts = [place("9") == 1000, place("2") == Fraction(1, 100), place("4") == 10, place("7") == Fraction(1, 1000)]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)
