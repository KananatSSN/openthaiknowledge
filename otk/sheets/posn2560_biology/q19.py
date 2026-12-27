"""Q19: which statements about polygenic traits are right? All three (ง): the
phenotypes grade into each other, each added dominant allele changes the trait,
and the environment matters too.

The generator reads the number of additive gene pairs off an F2 bar chart and
asks how many of the offspring show one extreme."""

from itertools import product


def solve(classes=7, total=1024):
    pairs = (classes - 1) // 2
    return pairs, total // 4 ** pairs


def check(classes=7, total=1024):
    """Cross the F1 out in full until the number of phenotypes matches."""
    for pairs in range(1, 6):
        doses = [sum(alleles) for alleles in product((0, 1), repeat=2 * pairs)]
        if len(set(doses)) == classes:
            return pairs, total * doses.count(0) // len(doses)
    return None


PARAMS = {"classes": 7, "total": 1024}
VARIANTS = [{"classes": 5, "total": 2048}, {"classes": 9, "total": 1024},
            {"classes": 9, "total": 5120}]
ANSWER = solve(**PARAMS)
