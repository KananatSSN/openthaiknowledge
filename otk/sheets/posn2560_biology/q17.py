"""Q17: 40 long red, 10 short red, 10 long yellow, 40 short yellow offspring.
The two rare classes are recombinants, so T and R are linked: only statement C
is right, the paper's option ค.

The paper crosses "long red x long red", which cannot give 40:10:10:40 if both
parents are double heterozygotes; the counts are those of a test cross, so the
generator says TtRr x ttrr. The answer is (arrangement, map distance in cM)."""


def solve(counts=(40, 10, 10, 40)):
    long_red, short_red, long_yellow, short_yellow = counts
    same, swapped = long_red + short_yellow, short_red + long_yellow
    if same == swapped:
        return None
    phase = "coupling" if same > swapped else "repulsion"
    return phase, 100 * min(same, swapped) / sum(counts)


def check(counts=(40, 10, 10, 40)):
    """Try every arrangement and distance; keep the one that predicts the counts best."""
    total, best = sum(counts), None
    for phase in ("coupling", "repulsion"):
        for half_cm in range(0, 100):
            r = half_cm / 200
            kept, crossed = (1 - r) / 2 * total, r / 2 * total
            expected = ((kept, crossed, crossed, kept) if phase == "coupling"
                        else (crossed, kept, kept, crossed))
            error = sum((a - b) ** 2 for a, b in zip(counts, expected))
            if best is None or error < best[0]:
                best = (error, phase, half_cm / 2)
    return best[1], best[2]


PARAMS = {"counts": (40, 10, 10, 40)}
VARIANTS = [{"counts": (7, 42, 44, 7)}, {"counts": (91, 11, 13, 85)},
            {"counts": (18, 80, 84, 18)}]
ANSWER = solve(**PARAMS)
