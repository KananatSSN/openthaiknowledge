"""Q119: A and B hold the same number of species, four each (ข). D holds the most trees but only three species, and C is mostly
one species. By an index that also weighs evenness, A is the most varied."""

PICTURE = {
    'even': 'even',
    'three': 'three_kinds',
    'ruled': 'ruled',
    'forty': 'graded',
}
# forest: trees of each of four species
FACTS = {
    'even': (20, 20, 20, 20),
    'graded': (40, 30, 20, 10),
    'ruled': (65, 20, 10, 5),
    'three_kinds': (80, 30, 10, 0),
}
WANTED = {
    'even': lambda f: max(f) == min(f),
    'three': lambda f: 0 in f,
    'ruled': lambda f: 0 not in f and max(f) > sum(f) / 2,
    'forty': lambda f: max(f) / sum(f) == 0.4,
}


def solve(case='even', parts=('even', 'graded', 'ruled', 'three_kinds')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='even', parts=('even', 'graded', 'ruled', 'three_kinds')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Judge the printed statements by the number of species in each area."""
    areas = dict(zip("ABCD", FACTS.values()))
    species = {area: sum(count > 0 for count in counts) for area, counts in areas.items()}
    trees = {area: sum(counts) for area, counts in areas.items()}
    says = {"ก": False, "ข": species["A"] == species["B"], "ค": species["D"] == max(species.values()) and trees["D"] == max(trees.values()), "ง": species["C"] > species["B"]}
    return [option for option, true in says.items() if true]                # ก: equal totals do not make equal diversity


PARAMS = {"case": 'even', "parts": ('even', 'graded', 'ruled', 'three_kinds')}
VARIANTS = [{"case": c, "parts": ('ruled', 'even', 'three_kinds', 'graded')} for c in PICTURE if c != 'even']
ANSWER = solve(**PARAMS)
