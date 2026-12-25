"""ข้อ 28 — 8.08% below 155 is z = −1.4, so σ = 5; 170 is z = 1.6, and 0.4192 + 0.4452 = 0.8644 or 86.44%.

Table, as printed: z 1.30, 1.40, 1.50, 1.60, 1.70 with areas 0.4032, 0.4192, 0.4332, 0.4452, 0.4545 (the last should be
0.4554 but is not used). ``check`` works from the error function, so it agrees to about 0.01%."""
import math
from fractions import Fraction

PARAMS = {'mean': 162, 'lo': 155, 'hi': 170, 'below': 0.0808}
ANSWER = 86.44
TOL = 5e-4
VARIANTS = [{'mean': 165, 'lo': 150, 'hi': 178, 'below': 0.0668}, {'lo': 149, 'hi': 177, 'below': 0.0968},
            {'mean': 160, 'lo': 144, 'hi': 174, 'below': 0.0548}]
AREA = {Fraction(13, 10): 0.4032, Fraction(7, 5): 0.4192, Fraction(3, 2): 0.4332, Fraction(8, 5): 0.4452}


def solve(mean, lo, hi, below):
    z = next(z for z, a in AREA.items() if abs(0.5 - a - below) < 1e-9)
    return 100 * (AREA[z] + AREA[(hi - mean) * z / (mean - lo)])


def check(mean, lo, hi, below):
    phi = lambda z: (1 + math.erf(z / math.sqrt(2))) / 2
    a, b = 0.0, 100.0                                    # σ: a wider curve leaves more below lo
    for _ in range(80):
        s = (a + b) / 2
        a, b = (s, b) if phi((lo - mean) / s if s else -99) < below else (a, s)
    return 100 * (phi((hi - mean) / a) - below)
