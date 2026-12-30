"""ข้อ 21 — (10 + 6 + 15.7) · 200 · 10 litres. The answer is the option number.

``check`` adds the surfaces of the floor, the walls and the vault; o lists the options."""
PARAMS = {'o': (3200, 6340, 31400, 32000, 63400)}
ANSWER = 5
VARIANTS = [{'o': (3200, 63400, 31400, 32000, 6340)}]


def solve(o=(3200, 6340, 31400, 32000, 63400)):
    return o.index((1000 + 600 + 314 * 5) * 200 * 10 // 100) + 1


def check(o=(3200, 6340, 31400, 32000, 63400)):
    floor = 10 * 200
    walls = 2 * 3 * 200
    vault = 2 * 3.14 * 5 * 200 / 2
    ok = [k for k, v in enumerate(o, 1) if abs(v / 10 - floor - walls - vault) < 1e-6]
    return ok[0] if len(ok) == 1 else None

