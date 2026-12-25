"""ข้อ 45 — ก scored μ + 26; 24.2% below ข puts ข at z = −0.7, a score of μ − 14. μ + 26 = 2(μ − 14) gives μ = 54.

Table, as printed: z 0.7, 1.3, 2.42 with areas 0.2580, 0.4032, 0.4922. ก scored ``times`` as much as ข.
``check`` inverts the normal curve through the error function, so it agrees to about 3 decimals."""
import math

PARAMS = {'sd': 20, 'z': 1.3, 'below': 0.242, 'times': 2}
ANSWER = 54
TOL = 1e-3
VARIANTS = [{'sd': 10}, {'below': 0.0968}, {'below': 0.0078, 'times': 3}]
TABLE = {0.2580: 0.7, 0.4032: 1.3, 0.4922: 2.42}


def solve(sd, z, below, times):
    low = -TABLE[round(0.5 - below, 4)]
    return sd * (z - times * low) / (times - 1)


def check(sd, z, below, times):
    lo, hi = -6.0, 0.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (1 + math.erf(m / math.sqrt(2))) / 2 < below else (lo, m)
    a, b = 0.0, 1e4                                      # find μ with ก = times · ข
    for _ in range(100):
        mu = (a + b) / 2
        a, b = (mu, b) if mu + z * sd > times * (mu + lo * sd) else (a, mu)
    return a
