"""ข้อ 25 — The sample space is the set of the possible results. The results here are the heights of the students in the class, which is S; T also holds heights nobody in the class has.

This is the strict definition: exactly the possible results. If any set that contains every result counts (``wider``), T would do as well
and the answer would be option 1. The answer lists the sets that are a sample space. ``check`` tests sample classes."""
PARAMS = {'wider': False}
ANSWER = 'S'
VARIANTS = [{'wider': True}]


def solve(wider=False):
    return 'S, T' if wider else 'S'


def check(wider=False):
    classes = ([145, 150, 162, 177], [145, 149.5, 160, 160, 171, 177])
    out = {'S': True, 'T': True}
    for heights in classes:
        S = set(heights)
        T = {h / 2 for h in range(290, 355)}      # half centimetres from 145 to 177
        for name, space in (('S', S), ('T', T)):
            holds_all = all(h in space for h in heights)
            nothing_more = all(h in heights for h in space)
            out[name] = out[name] and holds_all and (wider or nothing_more)
    return ', '.join(n for n, good in out.items() if good)
