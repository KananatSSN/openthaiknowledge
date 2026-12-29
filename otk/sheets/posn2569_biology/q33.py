"""Q33: which sample holds the largest share of GMO? Gene A (250 bp) tells how much DNA was put in, so the
GMO band (150 bp) is compared with it, not looked at alone. S6 has a faint gene A band and a full GMO band (ง);
S3's bands are both thick because it has the most DNA."""

from fractions import Fraction

#: Amount of the (250 bp, 150 bp) product in each lane.
GEL_LANES = {"no_gmo": (3, 0), "trace_gmo": (3, 1), "most_dna": (5, 3), "most_gmo": (1, 3)}
#: Thickness of the (250 bp, 150 bp) bands in the paper's gel, estimated by eye from the page.
PAPER = {"S1": (4, 4), "S3": (9, 6), "S4": (4, 3), "S6": (2, 4)}
PICTURE = {"largest share": "most_gmo", "none": "no_gmo", "most DNA": "most_dna", "smallest share": "trace_gmo"}


def solve(case='largest share', parts=('no_gmo', 'trace_gmo', 'most_dna', 'most_gmo')):
    return parts.index(PICTURE[case]) + 1


def check(case="largest share", parts=('no_gmo', 'trace_gmo', 'most_dna', 'most_gmo')):
    share = {part: Fraction(GEL_LANES[part][1], GEL_LANES[part][0]) for part in parts}
    ranked = sorted(parts, key=share.get)
    wanted = {"largest share": ranked[-1], "none": next(p for p in parts if share[p] == 0),
              "smallest share": next(p for p in ranked if share[p] > 0),
              "most DNA": max(parts, key=lambda p: GEL_LANES[p][0])}[case]
    return parts.index(wanted) + 1


def paper():
    return max(PAPER, key=lambda lane: Fraction(PAPER[lane][1], PAPER[lane][0]))


PARAMS = {"case": 'largest share', "parts": ('no_gmo', 'trace_gmo', 'most_dna', 'most_gmo')}
VARIANTS = [{"case": c, "parts": ('most_dna', 'no_gmo', 'most_gmo', 'trace_gmo')} for c in PICTURE if c != 'largest share']
ANSWER = solve(**PARAMS)
