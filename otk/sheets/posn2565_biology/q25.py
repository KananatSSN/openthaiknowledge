"""Q25: heat makes the leaf with the added gene build far more cytokinin (ก)."""

PICTURE = {
    'switched': 'gene_hot',
    'leaky': 'gene_cool',
    'heat_only': 'plain_hot',
    'control': 'plain_cool',
}
# leaf: (heated, cytokinin after 4 h, yellow after 12 weeks)
FACTS = {
    'gene_hot': (True, 90, False),
    'gene_cool': (False, 16, False),
    'plain_hot': (True, 4, True),
    'plain_cool': (False, 2, True),
}
WANTED = {
    'switched': lambda f: f[0] and not f[2],
    'leaky': lambda f: not f[0] and not f[2],
    'heat_only': lambda f: f[0] and f[2],
    'control': lambda f: not f[0] and f[2],
}


def solve(case='switched', parts=('gene_hot', 'gene_cool', 'plain_hot', 'plain_cool')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='switched', parts=('gene_hot', 'gene_cool', 'plain_hot', 'plain_cool')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Check the four claims with sums of the paper's tables (three cytokinins, transformed or not)."""
    hot, rest = 54.6 + 120.6 + 35.1, 7.4 + 9.0 + 4.4
    rest_day, plain_day = 0.4 + 0.4 + 0.5, 0.5 + 0.4       # the last value is not printed
    claims = {"ก": hot > 5 * rest, "ข": hot < rest, "ค": rest_day > 2 * plain_day, "ง": False}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'switched', "parts": ('gene_hot', 'gene_cool', 'plain_hot', 'plain_cool')}
VARIANTS = [{"case": c, "parts": ('plain_hot', 'gene_hot', 'plain_cool', 'gene_cool')} for c in PICTURE if c != 'switched']
ANSWER = solve(**PARAMS)
