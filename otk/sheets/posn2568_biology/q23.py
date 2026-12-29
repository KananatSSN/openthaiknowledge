"""Q23: the wife is Hh and I(B)I(B), the husband hh and I(A)i, so their children have 4 possible genotypes, not 6 (ข is wrong)."""

PICTURE = {
    'paper': 'wavy_b',
    'a_only': 'straight_a',
    'ab_only': 'curly_ab',
    'a_or_o': 'wavy_o',
}
# child: (hair, blood group)
FACTS = {
    'wavy_b': ('wavy', 'B'),
    'straight_a': ('straight', 'A'),
    'curly_ab': ('curly', 'AB'),
    'wavy_o': ('wavy', 'O'),
}
WANTED = {
    'paper': lambda f: f[0] in ("wavy", "straight") and f[1] in ("AB", "B"),
    'a_only': lambda f: f[0] in ("wavy", "straight") and f[1] == "A",
    'ab_only': lambda f: f[1] == "AB",
    'a_or_o': lambda f: f[0] in ("curly", "wavy") and f[1] in ("A", "O"),
}


def solve(case='paper', parts=('wavy_b', 'straight_a', 'curly_ab', 'wavy_o')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='paper', parts=('wavy_b', 'straight_a', 'curly_ab', 'wavy_o')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def children(mother, father):
    """Every genotype two parents can give, each parent as ((hair, hair), (blood, blood))."""
    return {("".join(sorted(h1 + h2)), "".join(sorted(b1 + b2)))
            for h1 in mother[0] for h2 in father[0] for b1 in mother[1] for b2 in father[1]}


def look(genotype):
    hair, blood = genotype
    return {"HH": "curly", "Hh": "wavy", "hh": "straight"}[hair], blood.replace("i", "")[:1] * (len(set(blood) - {"i"}) == 1) or {"AB": "AB", "ii": "O"}[blood]


def paper():
    """The options that are not true."""
    found = children(("Hh", "BB"), ("hh", "Ai"))
    first = children((("H", "h"), ("B", "i")), (("H", "h"), ("A", "B")))
    share = [b for b in ("AB", "BB", "Ai", "Bi")]
    claims = {"ก": True, "ข": len(found) == 6, "ค": len({look(g) for g in found}) == 4,
              "ง": 2 * sum(look(("Hh", b))[1] == "B" for b in share) == len(share) and {b for _, b in first} == set(share)}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'paper', "parts": ('wavy_b', 'straight_a', 'curly_ab', 'wavy_o')}
VARIANTS = [{"case": c, "parts": ('curly_ab', 'wavy_b', 'wavy_o', 'straight_a')} for c in PICTURE if c != 'paper']
ANSWER = solve(**PARAMS)
