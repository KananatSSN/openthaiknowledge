"""Q86: Psilotum has synangia and Equisetum has sporangiophores (ค)."""

PICTURE = {
    'fused': 'psilotum',
    'shield': 'equisetum',
    'two': 'selaginella',
    'one': 'lycopodium',
}
# plant: (what bears the sporangia, kinds of spore)
FACTS = {
    'psilotum': ('synangium', 1),
    'equisetum': ('sporangiophore', 1),
    'lycopodium': ('sporophyll', 1),
    'selaginella': ('sporophyll', 2),
}
WANTED = {
    'fused': lambda f: f[0] == "synangium",
    'shield': lambda f: f[0] == "sporangiophore",
    'two': lambda f: f[1] == 2,
    'one': lambda f: f == ("sporophyll", 1),
}


def solve(case='fused', parts=('psilotum', 'equisetum', 'lycopodium', 'selaginella')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fused', parts=('psilotum', 'equisetum', 'lycopodium', 'selaginella')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'fused', "parts": ('psilotum', 'equisetum', 'lycopodium', 'selaginella')}
VARIANTS = [{"case": c, "parts": ('lycopodium', 'psilotum', 'selaginella', 'equisetum')} for c in PICTURE if c != 'fused']
ANSWER = solve(**PARAMS)
