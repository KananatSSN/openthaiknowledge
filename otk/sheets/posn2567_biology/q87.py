"""Q87: brown C+Ch by chinchilla CchCh gives three coats, not two (ข is wrong)."""

PICTURE = {
    'brown': 'all_brown',
    'himalayan': 'three',
    'white': 'white_quarter',
    'half': 'half_pale',
}
# parents: alleles, + brown, k chinchilla, h Himalayan, c white, strongest first
FACTS = {
    'all_brown': ('++', 'kk'),
    'three': ('+h', 'kh'),
    'white_quarter': ('+c', 'kc'),
    'half_pale': ('hc', 'kh'),
}
WANTED = {
    'brown': lambda f: set(coats(f)) == {'+'},
    'himalayan': lambda f: coats(f).count('h') == 1,
    'white': lambda f: coats(f).count('c') == 1,
    'half': lambda f: coats(f).count('h') == 2,
}


def solve(case='brown', parts=('all_brown', 'three', 'white_quarter', 'half_pale')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='brown', parts=('all_brown', 'three', 'white_quarter', 'half_pale')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def coats(parents):
    """The coats of the four equally likely young."""
    order = "+khc"
    return [min(a + b, key=order.index) for a in parents[0] for b in parents[1]]


def paper():
    """The one option that is not right."""
    options = {
        "ก": set(coats(("++", "kk"))) == {"+"},
        "ข": len(set(coats(("+h", "kh")))) == 2,
        "ค": coats(("+c", "kc")).count("c") == 1,
        "ง": coats(("hc", "kh")).count("h") == 2,
    }
    return [mark for mark, holds in options.items() if not holds]


PARAMS = {"case": 'brown', "parts": ('all_brown', 'three', 'white_quarter', 'half_pale')}
VARIANTS = [{"case": c, "parts": ('white_quarter', 'all_brown', 'half_pale', 'three')} for c in PICTURE if c != 'brown']
ANSWER = solve(**PARAMS)
