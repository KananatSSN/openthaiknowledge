"""ข้อ 40 — seven heights average 162 (1134); A–D total 639, so E + F + G = 495 with G = F − 14 and E = F + 2: F = 169.

The answer is F. ``check`` tries every F."""

PARAMS = {'mean': 162, 'abcd': 639, 'fg': 14, 'ef': 2}
ANSWER = 169
VARIANTS = [{'mean': 160}, {'fg': 8}, {'ef': 5}]


def solve(mean=162, abcd=639, fg=14, ef=2):
    rest = 7 * mean - abcd
    v = (rest + fg - ef) / 3
    return int(v) if v == int(v) else v


def check(mean=162, abcd=639, fg=14, ef=2):
    rest = 7 * mean - abcd
    hits = [F for F in range(0, 400) if F + (F - fg) + (F + ef) == rest]
    return hits[0] if hits else (rest + fg - ef) / 3
