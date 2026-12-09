"""ข้อ 40 — in BCD, ∠C = 80° and ∠D = 30°; in ABC, ∠C = 40° and ∠A = 15°; the sine rule gives AC, and triangle ACD then gives
∠ADC = 105°, so x = 105° − 30° = 75°.

The answer is x. ``solve`` uses the sine and cosine rules; ``check`` places C, D, builds B from its rays and bisects A along its ray."""

PARAMS = {'acd': 40.0, 'bca': 40.0, 'bdc': 30.0, 'cab': 15.0}
ANSWER = 75.0
VARIANTS = [{'cab': 20.0}, {'bdc': 35.0}, {'acd': 35.0, 'bca': 30.0}]
TOL = 1e-6


def solve(acd=40.0, bca=40.0, bdc=30.0, cab=15.0):
    import math
    s = lambda d: math.sin(math.radians(d))
    bcd = acd + bca
    cbd = 180 - bcd - bdc
    BC = s(bdc) / s(cbd)                                # CD = 1
    abc = 180 - bca - cab
    AC = BC * s(abc) / s(cab)
    AD = math.sqrt(AC * AC + 1 - 2 * AC * math.cos(math.radians(acd)))
    adc = math.degrees(math.acos((AD * AD + 1 - AC * AC) / (2 * AD)))
    return adc - bdc


def check(acd=40.0, bca=40.0, bdc=30.0, cab=15.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    D, C = (0.0, 0.0), (1.0, 0.0)
    ray = lambda P, deg, t: (P[0] + t * math.cos(math.radians(deg)), P[1] + t * math.sin(math.radians(deg)))
    hc, hd = 180 - acd - bca, bdc
    # B where the rays from C (heading hc) and D (heading hd) meet
    den = math.cos(math.radians(hc)) * math.sin(math.radians(hd)) - math.sin(math.radians(hc)) * math.cos(math.radians(hd))
    tc = ((D[0] - C[0]) * math.sin(math.radians(hd)) - (D[1] - C[1]) * math.cos(math.radians(hd))) / den
    B = ray(C, hc, tc)
    lo, hi = math.dist(B, C) * 1.0001, 100.0
    for _ in range(200):
        t = (lo + hi) / 2
        A = ray(C, 180 - acd, t)
        lo, hi = (t, hi) if ang(A, C, B) > cab else (lo, t)
    A = ray(C, 180 - acd, lo)
    return ang(D, A, B)
