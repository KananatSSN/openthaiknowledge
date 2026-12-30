"""ข้อ 21 — The third square shows the cells that are white in both others. The answer is the option number.

``check`` finds the rule cell by cell in the sets 1 and 2; o lists the options."""
PARAMS = {'o': ('0000001111110011', '0011000000111111', '0000011001101111', '0000001101110111', '0000001100111111')}
ANSWER = 5
VARIANTS = [{'o': ('0000001100111111', '0011000000111111', '0000011001101111', '0000001101110111', '0000001111110011')}]


def solve(o=('0000001111110011', '0011000000111111', '0000011001101111', '0000001101110111', '0000001100111111')):
    left, right = 0b0100110001100110, 0b1011000010000000
    ok = [k for k, s in enumerate(o, 1) if (left | int(s, 2)) == 0xFFFF ^ right]
    return ok[0] if len(ok) == 1 else None


def check(o=('0000001111110011', '0011000000111111', '0000011001101111', '0000001101110111', '0000001100111111')):
    sets = (('1010111000110011', '0001111011101110', '0100000100000000'), ('0001110001110111', '1100110100100010', '0010001010001000'))
    rule = {}
    for a, b, c in sets:
        for x, y, z in zip(a, b, c):
            assert rule.setdefault((x, y), z) == z
    ok = [k for k, s in enumerate(o, 1) if ''.join(rule[p] for p in zip('0100110001100110', s)) == '1011000010000000']
    return ok[0] if len(ok) == 1 else None

