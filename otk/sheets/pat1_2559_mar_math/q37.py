"""ข้อ 37 — the women's mean is also 64, so the class variance is (18·10 + 12·25)/30 = 16; 22.66% is z = −0.75:
64 − 0.75 · 4 = 61.

Table, as printed: z 0.5, 0.6, 0.75, 1.0, 1.25 with areas 0.1915, 0.2257, 0.2734, 0.3413, 0.3944. ``check`` inverts the
normal curve through the error function, so it agrees to about 3 decimals."""
import math

PARAMS = {'n': 30, 'men': 18, 'mean': 64, 'var_m': 10, 'sd_w': 5, 'below': 0.2266}
ANSWER = 61
TOL = 1e-3
VARIANTS = [{'below': 0.1587}, {'men': 10, 'sd_w': 6}, {'below': 0.8944, 'mean': 50}]
TABLE = {0.1915: 0.5, 0.2257: 0.6, 0.2734: 0.75, 0.3413: 1.0, 0.3944: 1.25}


def solve(n, men, mean, var_m, sd_w, below):
    sd = math.sqrt((men * var_m + (n - men) * sd_w ** 2) / n)
    z = TABLE[round(abs(below - 0.5), 4)] * (1 if below > 0.5 else -1)
    return mean + z * sd


def check(n, men, mean, var_m, sd_w, below):
    total = (sum((s * math.sqrt(var_m)) ** 2 for s in [1, -1] * (men // 2))
             + sum((s * sd_w) ** 2 for s in [1, -1] * ((n - men) // 2)))
    sd = math.sqrt(total / n)
    lo, hi = mean - 10 * sd, mean + 10 * sd
    for _ in range(80):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (1 + math.erf((x - mean) / sd / math.sqrt(2))) / 2 < below else (lo, x)
    return lo
