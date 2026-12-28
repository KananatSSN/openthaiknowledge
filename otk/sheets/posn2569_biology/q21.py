"""Q21: 2n = 12 and one pair fails to part in meiosis I: the gametes hold 5, 5, 7 and 7 chromosomes (ก)."""

from itertools import product

#: Copies of the (long, middle, short) chromosome in the four gametes, 2n = 6.
MEIOSES = {
    "no_fault": ((1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1)),
    "first_one_pair": ((1, 2, 1), (1, 2, 1), (1, 0, 1), (1, 0, 1)),
    "second_one_pair": ((1, 2, 1), (1, 0, 1), (1, 1, 1), (1, 1, 1)),
    "first_two_pairs": ((1, 2, 2), (1, 2, 2), (1, 0, 0), (1, 0, 0)),
}
PICTURE = {"meiosis I": "first_one_pair", "meiosis II": "second_one_pair", "two pairs": "first_two_pairs",
           "no fault": "no_fault"}


def gametes(pairs, first=(), second=()):
    """Follow every chromosome: pairs in ``first`` stay together in meiosis I, sisters in ``second`` in one cell of II."""
    cells = [[], []]
    for pair in range(pairs):
        homologues = [(pair, "M"), (pair, "P")]
        if pair in first:
            cells[0] += homologues
        else:
            cells[0].append(homologues[0])
            cells[1].append(homologues[1])
    out = []
    for number, cell in enumerate(cells):
        halves = [[], []]
        for chromosome in cell:
            if number == 0 and chromosome[0] in second:
                halves[0] += [chromosome, chromosome]
            else:
                halves[0].append(chromosome)
                halves[1].append(chromosome)
        out += halves
    return sorted(len(g) for g in out)


def solve(case='meiosis I', parts=('no_fault', 'first_one_pair', 'second_one_pair', 'first_two_pairs')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case="meiosis I", parts=("no_fault", "first_one_pair", "second_one_pair", "first_two_pairs")):
    fault = {"meiosis I": ((1,), ()), "meiosis II": ((), (1,)), "two pairs": ((1, 2), ()), "no fault": ((), ())}[case]
    wanted = gametes(3, *fault)
    found = [mark for mark, part in zip("ABCD", parts) if sorted(map(sum, MEIOSES[part])) == wanted]
    return found[0] if len(found) == 1 else None


def paper():
    """The printed options that a fault of one pair out of six in meiosis I can give."""
    options = {"ก": [5, 5, 7, 7], "ข": [5, 5, 6, 8], "ค": [5, 6, 6, 7], "ง": [4, 4, 8, 8]}
    results = [gametes(6, (pair,)) for pair, _ in product(range(6), "x")]
    return [mark for mark, counts in options.items() if counts in results]


PARAMS = {"case": 'meiosis I', "parts": ('no_fault', 'first_one_pair', 'second_one_pair', 'first_two_pairs')}
VARIANTS = [{"case": c, "parts": ('second_one_pair', 'no_fault', 'first_two_pairs', 'first_one_pair')} for c in PICTURE if c != 'meiosis I']
ANSWER = solve(**PARAMS)
