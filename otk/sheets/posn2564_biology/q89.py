"""Q89: a coronavirus has RNA, and copying RNA makes more mistakes than copying DNA (ก)."""

PICTURE = {
    'corona': 'corona',
    'flu': 'flu',
    'phage': 'phage',
    'hiv': 'hiv',
}
# virus: (genetic material, how it is made up)
FACTS = {
    'corona': ('RNA', 'one strand in a spiky ball'),
    'flu': ('RNA', 'eight pieces in a spiky ball'),
    'phage': ('DNA', 'double strand in a head with legs'),
    'hiv': ('RNA', 'two strands with an enzyme that makes DNA'),
}
WANTED = {
    'corona': lambda f: f == ("RNA", "one strand in a spiky ball"),
    'flu': lambda f: "eight" in f[1],
    'phage': lambda f: f[0] == "DNA",
    'hiv': lambda f: "enzyme" in f[1],
}


def solve(case='corona', parts=('corona', 'flu', 'phage', 'hiv')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='corona', parts=('corona', 'flu', 'phage', 'hiv')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The claim that matches the virus and explains its quick change."""
    copies_loosely = {"RNA": True, "DNA": False, "RNA and DNA": False}
    kind = FACTS["corona"][0]
    options = {"ก": "RNA", "ข": "RNA and DNA", "ค": "its animal hosts", "ง": "its human hosts"}
    return [mark for mark, why in options.items() if why == kind and copies_loosely[why]]


PARAMS = {"case": 'corona', "parts": ('corona', 'flu', 'phage', 'hiv')}
VARIANTS = [{"case": c, "parts": ('phage', 'corona', 'hiv', 'flu')} for c in PICTURE if c != 'corona']
ANSWER = solve(**PARAMS)
