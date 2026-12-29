"""Q83: curly without lobes and wavy with lobes can have a child unlike both (ค)."""

PICTURE = {
    'every': 'all_wavy',
    'straight': 'all_straight',
    'curls': 'new_look',
    'mixed': 'half_wavy',
}
# parents: genotypes of the two, hair then ear lobe
FACTS = {
    'all_wavy': ('CC EE', 'SS ee'),
    'half_wavy': ('CS Ee', 'SS Ee'),
    'new_look': ('CC ee', 'CS Ee'),
    'all_straight': ('SS Ee', 'SS Ee'),
}
WANTED = {
    'every': lambda f: looks(f) == {('CS', True)},
    'straight': lambda f: {hair for hair, _ in looks(f)} == {'SS'},
    'curls': lambda f: ('CC', False) in looks(f),
    'mixed': lambda f: ('CS', False) in looks(f) and ('SS', False) in looks(f),
}


def solve(case='every', parts=('all_wavy', 'half_wavy', 'new_look', 'all_straight')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='every', parts=('all_wavy', 'half_wavy', 'new_look', 'all_straight')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def looks(parents):
    """Everything a child can look like: hair pair, and whether the lobe hangs free."""
    (hair, lobe), (other_hair, other_lobe) = (genes.split() for genes in parents)
    return {("".join(sorted(a + b)), "E" in c + d) for a in hair for b in other_hair for c in lobe for d in other_lobe}


def paper():
    """The one option that holds for every genotype the parents could have."""
    free, none = ("EE", "Ee"), ("ee",)

    def families(first, first_lobe, second, second_lobe):
        return [looks((f"{first} {a}", f"{second} {b}")) for a in first_lobe for b in second_lobe]
    a = all(found == {("CS", True)} for found in families("CC", free, "SS", none))
    b = any(("CC", False) in found for found in families("CS", free, "SS", free))
    c = any(found - {("CC", False), ("CS", True)} for found in families("CC", none, "CS", free))
    d = all(found == {("SS", True)} for found in families("SS", free, "SS", free))
    return [mark for mark, holds in {"ก": a, "ข": b, "ค": c, "ง": d}.items() if holds]


PARAMS = {"case": 'every', "parts": ('all_wavy', 'half_wavy', 'new_look', 'all_straight')}
VARIANTS = [{"case": c, "parts": ('new_look', 'all_wavy', 'all_straight', 'half_wavy')} for c in PICTURE if c != 'every']
ANSWER = solve(**PARAMS)
