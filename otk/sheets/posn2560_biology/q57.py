"""Q57: in which set do all the plants have the same number of kinds of spore? Pine,
lotus and water clover (ค), all with two. Each other set mixes one kind with two."""

KINDS = {"psilotum": 1, "horsetail": 1, "birds_nest_fern": 1, "maidenhair": 1, "clubmoss": 1,
         "selaginella": 2, "quillwort": 2, "salvinia": 2, "water_clover": 2, "cycad": 2, "pine": 2,
         "lotus": 2}
SEED_PLANTS = {"cycad", "pine", "lotus"}
WATER_FERNS = {"salvinia", "water_clover"}
LIGULE_LYCOPHYTES = {"selaginella", "quillwort"}


def solve(sets=(("psilotum", "horsetail", "selaginella"), ("birds_nest_fern", "salvinia", "cycad"),
                ("pine", "lotus", "water_clover"), ("horsetail", "maidenhair", "quillwort"))):
    found = [i + 1 for i, trio in enumerate(sets) if len({KINDS[p] for p in trio}) == 1]
    return found[0] if len(found) == 1 else None


def check(sets=(("psilotum", "horsetail", "selaginella"), ("birds_nest_fern", "salvinia", "cycad"),
                ("pine", "lotus", "water_clover"), ("horsetail", "maidenhair", "quillwort"))):
    """Two kinds of spore arose in three lines only: seed plants, water ferns, ligulate lycophytes."""
    two = SEED_PLANTS | WATER_FERNS | LIGULE_LYCOPHYTES
    found = [i + 1 for i, trio in enumerate(sets) if len(two & set(trio)) in (0, len(trio))]
    return found[0] if len(found) == 1 else None


PARAMS = {"sets": (("psilotum", "horsetail", "selaginella"), ("birds_nest_fern", "salvinia", "cycad"),
                   ("pine", "lotus", "water_clover"), ("horsetail", "maidenhair", "quillwort"))}
VARIANTS = [
    {"sets": (("clubmoss", "psilotum", "maidenhair"), ("pine", "cycad", "horsetail"),
              ("lotus", "salvinia", "clubmoss"), ("quillwort", "maidenhair", "pine"))},
    {"sets": (("salvinia", "pine", "psilotum"), ("quillwort", "selaginella", "cycad"),
              ("lotus", "horsetail", "clubmoss"), ("water_clover", "maidenhair", "pine"))},
    {"sets": (("cycad", "lotus", "maidenhair"), ("selaginella", "clubmoss", "psilotum"),
              ("water_clover", "horsetail", "lotus"), ("birds_nest_fern", "horsetail", "psilotum"))}]
ANSWER = solve(**PARAMS)
