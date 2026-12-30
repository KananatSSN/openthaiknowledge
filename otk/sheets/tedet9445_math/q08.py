"""ข้อ 8 — 23% and 41% of 160 cm. The answer is the option number.

``check`` divides each option by the height; o lists the options in tenths of a millimetre of the chair and the table."""
PARAMS = {'o': ((368, 656), (368, 665), (386, 656), (386, 665), (386, 686))}
ANSWER = 1
VARIANTS = [{'o': ((368, 665), (386, 656), (368, 656), (386, 665), (386, 686))}]


def solve(o=((368, 656), (368, 665), (386, 656), (386, 665), (386, 686))):
    return o.index((23 * 160 // 10, 41 * 160 // 10)) + 1


def check(o=((368, 656), (368, 665), (386, 656), (386, 665), (386, 686))):
    ok = [k for k, (a, b) in enumerate(o, 1) if abs(a / 1600 - 0.23) < 1e-9 and abs(b / 1600 - 0.41) < 1e-9]
    return ok[0] if len(ok) == 1 else None

