"""Q51: heat, not helicase, parts the strands in PCR, so ก is the false claim."""

PICTURE = {
    'apart': 'part',
    'bind': 'primer',
    'build': 'extend',
    'virus': 'rna_copy',
}
# step: degrees Celsius
FACTS = {
    'rna_copy': 50,
    'part': 95,
    'primer': 58,
    'extend': 72,
}
WANTED = {
    'apart': lambda f: f == max(FACTS.values()),
    'bind': lambda f: f == 58,
    'build': lambda f: f == 72,
    'virus': lambda f: f == min(FACTS.values()),
}


def solve(case='apart', parts=('rna_copy', 'part', 'primer', 'extend')):
    return parts.index(PICTURE[case]) + 1


def check(case='apart', parts=('rna_copy', 'part', 'primer', 'extend')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'apart', "parts": ('rna_copy', 'part', 'primer', 'extend')}
VARIANTS = [{"case": c, "parts": ('primer', 'rna_copy', 'extend', 'part')} for c in PICTURE if c != 'apart']
ANSWER = solve(**PARAMS)
