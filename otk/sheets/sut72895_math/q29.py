"""ข้อ 29 — เวกเตอร์ที่ตั้งฉากกับ r′(t) สำหรับ r = cos(kt)i + sin(kt)j + 2k (k = 2): r′ = k⟨−sin kt, cos kt, 0⟩.

Only option 4, r itself (|r| constant ⇒ r ⊥ r′), is perpendicular for every t. ``solve`` expands the dot products
into a·sin·cos + b·(cos² − sin²) + const and keeps those that vanish identically; ``check`` samples t.
"""

import math

PARAMS = {"k": 2.0}
ANSWER = (4,)
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": -2.0}]


def _options(k):
    return {1: lambda t: (math.sin(k * t), math.cos(k * t), 0.0), 2: lambda t: (-math.sin(k * t), math.cos(k * t), 0.0),
            3: lambda t: (-2 * math.sin(k * t), 2 * math.cos(k * t), 0.0), 4: lambda t: (math.cos(k * t), math.sin(k * t), 2.0),
            5: lambda t: (2 * math.cos(k * t), -2 * math.sin(k * t), -1.0)}


# s • (r′/k) with r′/k = (−sin, cos, 0), worked by hand for each option as the coefficients of
# (sin·cos, sin², cos²): e.g. option 1 gives −sin² + cos², option 5 gives −2 sin cos − 2 sin cos.
EXPANSION = {1: (0.0, -1.0, 1.0), 2: (0.0, 1.0, 1.0), 3: (0.0, 2.0, 2.0), 4: (0.0, 0.0, 0.0), 5: (-4.0, 0.0, 0.0)}


def solve(k=2.0):
    return tuple(o for o, coeffs in EXPANSION.items() if all(c == 0 for c in coeffs))


def check(k=2.0):
    def rp(t):
        return (-k * math.sin(k * t), k * math.cos(k * t), 0.0)

    return tuple(o for o, s in _options(k).items()
                 if all(abs(sum(a * b for a, b in zip(s(t), rp(t)))) < 1e-12 for t in (0.1, 0.7, 1.9, -2.4)))
