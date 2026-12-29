"""Q25: a sperm nucleus holds X pg of DNA. A spermatogonium that is dividing, before cytokinesis, holds 4X (ค):
twice for two sets of chromosomes and twice again for the S phase."""

#: Stage: (chromosomes in the drawn cell, chromatids in each), for a species with 2n = 4.
SPERM_STAGES = {"dividing": (8, 1), "primary": (4, 2), "secondary": (2, 2), "sperm": (2, 1)}
#: (sets of chromosomes when the cell formed, times S phase has doubled the DNA since)
HISTORY = {"dividing": (2, 1), "primary": (2, 1), "secondary": (1, 1), "sperm": (1, 0)}


def solve(stage="dividing", sperm=1):
    sets, doublings = HISTORY[stage]
    return sperm * sets * 2 ** doublings


def check(stage="dividing", sperm=1):
    """Count the DNA molecules (chromatids) in the drawn cell and compare with the sperm."""
    chromosomes, chromatids = SPERM_STAGES[stage]
    one, single = SPERM_STAGES["sperm"]
    return sperm * chromosomes * chromatids // (one * single)


PARAMS = {"stage": "dividing", "sperm": 1}
VARIANTS = [{"stage": s, "sperm": x} for s, x in (("primary", 4), ("secondary", 6), ("sperm", 8))]
ANSWER = solve(**PARAMS)
