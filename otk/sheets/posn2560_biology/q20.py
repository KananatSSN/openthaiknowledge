"""Q20: a mother heterozygous for baldness (B) and haemophilia, a father
heterozygous for baldness without haemophilia. Baldness is dominant in males and
recessive in females. A bald son with haemophilia: 1/2 x 3/4 x 1/2 = 3/16, the
paper's option ข."""

from fractions import Fraction
from itertools import product


def solve(mother="Bb", father="Bb", sex="son", bald=True, haemophilia=True):
    """The mother carries haemophilia (X^H X^h); the father does not have it."""
    both = Fraction(mother.count("B"), 2) * Fraction(father.count("B"), 2)
    none = Fraction(mother.count("b"), 2) * Fraction(father.count("b"), 2)
    share = 1 - none if sex == "son" else both
    ill = Fraction(1, 2) if sex == "son" else Fraction(0)
    return (Fraction(1, 2) * (share if bald else 1 - share)
            * (ill if haemophilia else 1 - ill))


def check(mother="Bb", father="Bb", sex="son", bald=True, haemophilia=True):
    """Count every equally likely child."""
    hits = total = 0
    for a, b, x, other in product(mother, father, ("H", "h"), ("H", "Y")):
        total += 1
        child = "son" if other == "Y" else "daughter"
        dominant = (a + b).count("B")
        is_bald = dominant >= (1 if child == "son" else 2)
        ill = x == "h" and other == "Y"
        hits += (child, is_bald, ill) == (sex, bald, haemophilia)
    return Fraction(hits, total)


PARAMS = {"mother": "Bb", "father": "Bb", "sex": "son", "bald": True, "haemophilia": True}
VARIANTS = [
    {"mother": "Bb", "father": "bb", "sex": "son", "bald": True, "haemophilia": False},
    {"mother": "Bb", "father": "Bb", "sex": "daughter", "bald": True, "haemophilia": False},
    {"mother": "BB", "father": "Bb", "sex": "daughter", "bald": False, "haemophilia": False},
]
ANSWER = solve(**PARAMS)
