"""Q36: which map of the 3,000 bp plasmid fits the fragments? ข.

EcoRI cuts twice, 400 bp apart, and the 400 bp piece is still whole in the triple digest, so the two EcoRI sites are
neighbours; ง is out. HindIII + NotI gives 600, 800 and 1,600, and only the 1,600 piece is cut by EcoRI
(500 + 400 + 700). The table alone does not say which two sites end the 1,600 piece, so the drawn arcs decide. All four
maps use the same five marks; ข is the only one with the EcoRI sites on the shortest arc, about 330 bp by
measurement, against 560 in ก; in ค HindIII to HindIII would be about 1,125, which is not a fragment.
"""

from itertools import permutations

PLASMID_SIZE = 3000
RESTRICTION_MAPS = {
    "near_e_long_h": {"NotI": (0,), "HindIII": (800, 2400), "EcoRI": (1300, 1700)},
    "near_e_short_h": {"NotI": (0,), "HindIII": (1200, 2600), "EcoRI": (1600, 2000)},
    "far_e_long_h": {"NotI": (0,), "HindIII": (800, 2400), "EcoRI": (1000, 2000)},
    "far_e_short_h": {"NotI": (0,), "HindIII": (1200, 2600), "EcoRI": (500, 1500)},
}
#: The paper's maps: sites clockwise, with their angles from the top measured on the page.
PAPER = {
    "ก": (("HindIII", 321), ("EcoRI", 59), ("EcoRI", 127), ("HindIII", 166), ("NotI", 235)),
    "ข": (("NotI", 321), ("HindIII", 59), ("EcoRI", 127), ("EcoRI", 166), ("HindIII", 235)),
    "ค": (("HindIII", 11), ("NotI", 59), ("EcoRI", 127), ("EcoRI", 166), ("HindIII", 236)),
    "ง": (("HindIII", 321), ("EcoRI", 59), ("HindIII", 127), ("EcoRI", 166), ("NotI", 235)),
}
TABLE = {("NotI",): [3000], ("EcoRI",): [400, 2600], ("HindIII", "NotI"): [600, 800, 1600],
         ("NotI", "HindIII", "EcoRI"): [400, 500, 600, 700, 800]}


def digest(sites, enzymes, size=PLASMID_SIZE):
    """Fragments of a circle cut at every site of the enzymes, smallest first."""
    cuts = sorted(place for name in enzymes for place in sites[name])
    return sorted((b - a) % size or size for a, b in zip(cuts, cuts[1:] + cuts[:1]))


def results(part):
    return digest(RESTRICTION_MAPS[part], ("EcoRI",)), digest(RESTRICTION_MAPS[part], ("HindIII", "NotI"))


PICTURE = {part: part for part in RESTRICTION_MAPS}


def solve(case='near_e_long_h', parts=('near_e_long_h', 'near_e_short_h', 'far_e_long_h', 'far_e_short_h')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case="near_e_long_h", parts=('near_e_long_h', 'near_e_short_h', 'far_e_long_h', 'far_e_short_h')):
    """Walk round each circle base pair by base pair, counting between cuts."""
    def walk(part, enzymes):
        cuts = {place for name in enzymes for place in RESTRICTION_MAPS[part][name]}
        pieces, run = [], 0
        for step in range(1, PLASMID_SIZE + 1):
            run += 1
            if (min(cuts) + step) % PLASMID_SIZE in cuts:
                pieces.append(run)
                run = 0
        return sorted(pieces)
    wanted = results(case)
    found = [mark for mark, part in zip("ABCD", parts) if (walk(part, ["EcoRI"]), walk(part, ["HindIII", "NotI"])) == wanted]
    return found[0] if len(found) == 1 else None


def paper():
    """For each printed order of sites: the smallest squared misfit of its arcs, over all lengths that fit the table."""
    fits = {}
    for option, marks in PAPER.items():
        arcs = [((b - a) % 360) * PLASMID_SIZE / 360 for (_, a), (_, b) in zip(marks, marks[1:] + marks[:1])]
        for lengths in permutations((400, 500, 600, 700, 800)):
            sites, at = {}, 0
            for (name, _), length in zip(marks, lengths):
                sites.setdefault(name, []).append(at)
                at += length
            if all(digest(sites, enzymes) == pieces for enzymes, pieces in TABLE.items()):
                misfit = sum((a - b) ** 2 for a, b in zip(arcs, lengths))
                fits[option] = min(misfit, fits.get(option, misfit))
    return fits


PARAMS = {"case": 'near_e_long_h', "parts": ('near_e_long_h', 'near_e_short_h', 'far_e_long_h', 'far_e_short_h')}
VARIANTS = [{"case": c, "parts": ('far_e_long_h', 'near_e_long_h', 'far_e_short_h', 'near_e_short_h')} for c in PICTURE if c != 'near_e_long_h']
ANSWER = solve(**PARAMS)
