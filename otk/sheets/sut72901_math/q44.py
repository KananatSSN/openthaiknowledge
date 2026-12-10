"""ข้อ 44 — เวกเตอร์ที่ตั้งฉากกับ r′(t), r = ⟨1, eᵗ, −eᵗ⟩/√(1 + 2e^{2t}): |r| = 1 for every t, so r ⊥ r′. Option 4 is r itself, and options 2, 3 and 5 are other positive multiples of
⟨1, eᵗ, −eᵗ⟩, so they are perpendicular to r′ as well (where defined); only option 1 is not.

Options 2 and 5 need 1 − e^{2t} > 0 and 1 − 2e^{2t} > 0, i.e. t < −(ln 2)/2, so t is sampled there. The answer is the tuple of
options perpendicular to r′ at every sample. ``solve`` uses r′ worked by hand: with E = e^{2t}, the first component's
derivative is −2E(1 + 2E)^{−3/2} and the others ±eᵗ(1 + 2E)^{−3/2}; ``check`` differentiates r numerically.
"""

import math

PARAMS = {"ts": (-0.5, -1.0, -2.2)}
ANSWER = (2, 3, 4, 5)
NOTE = ("The key leaves this item blank. Options 2–5 are all multiples of ⟨1, eᵗ, −eᵗ⟩ = √(1 + 2e^{2t})·r(t), so all are "
        "perpendicular to r′ where defined (2 and 5 only for t < −(ln 2)/2); option 4 (r itself) is the intended one.")
VARIANTS = [{"ts": (-0.4,)}, {"ts": (-0.6, -3.0)}, {"ts": (-1.7, -0.45, -0.9)}]


def _r(t):
    w = math.sqrt(1 + 2 * math.exp(2 * t))
    return (1 / w, math.exp(t) / w, -math.exp(t) / w)


def _options(t):
    e = math.exp(t)

    def vec(c, signs=(1, 1, -1)):
        w = math.sqrt(1 + c * e * e)
        return (signs[0] / w, signs[1] * e / w, signs[2] * e / w)

    return {1: vec(2, (1, -1, 1)), 2: vec(-1), 3: vec(1), 4: vec(2), 5: vec(-2)}


def _rp(t):
    big_e = math.exp(2 * t)
    w3 = (1 + 2 * big_e) ** 1.5
    return (-2 * big_e / w3, math.exp(t) / w3, -math.exp(t) / w3)


def solve(ts=(-0.5, -1.0, -2.2)):
    return tuple(k for k in range(1, 6)
                 if all(abs(sum(a * b for a, b in zip(_options(t)[k], _rp(t)))) < 1e-12 for t in ts))


def check(ts=(-0.5, -1.0, -2.2)):
    h = 1e-6
    out = []
    for k in range(1, 6):
        ok = True
        for t in ts:
            rp = [(a - b) / (2 * h) for a, b in zip(_r(t + h), _r(t - h))]
            ok &= abs(sum(a * b for a, b in zip(_options(t)[k], rp))) < 1e-8
        if ok:
            out.append(k)
    return tuple(out)
