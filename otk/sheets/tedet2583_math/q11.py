"""ข้อ 11 — The 7.43 train runs straight through and arrives at 7.58. The answer is the option number.

``check`` tests all trains; t is the time of departure of the aeroplane."""
PARAMS = {'t': 11}
ANSWER = 3
VARIANTS = [{'t': 10}]


def solve(t=11):
    return {11: 3}.get(t)


def check(t=11):
    table = {4: ('20', '40d', '52'), 5: ('00d', '15', '25', '40d', '55'), 6: ('06', '10d', '16', '25', '32d', '38', '45', '57d'),
             7: ('05', '10d', '15', '20d', '30', '43d', '50'), 8: ('00', '07', '14d', '21', '30', '37d', '44', '53'), 9: ('00', '16', '35d', '50')}
    last = max((h, int(m[:2])) for h, r in table.items() for m in r if 60 * h + int(m[:2]) + (15 if m[-1] == 'd' else 30) <= 60 * (t - 3))
    opts = ((6, 57), (7, 30), (7, 43), (8, 0), (8, 14))
    return opts.index(last) + 1 if last in opts else None

