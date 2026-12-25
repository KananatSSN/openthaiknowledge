"""ข้อ 24 — in a normal distribution the mode is the mean, so (ก): z = −2, true. 50% − 34.1% = 15.9% means z = −1, s = 6 and 6/60 = 0.1: (ข) is
true.

``z`` is the claim of (ก); ``low``, ``mark`` and ``cv`` are the 15.9, 54 and 0.1. The answer is (ก, ข). ``check`` uses the error
function in place of the table."""
import math

PARAMS = {'z': -2, 'low': 15.9, 'mark': 54, 'cv': 0.1}
ANSWER = (True, True)
VARIANTS = [{'z': 2}, {'low': 30.8}, {'mark': 48, 'low': 2.3}]
TABLE = {0.192: 0.5, 0.341: 1.0, 0.433: 1.5, 0.477: 2.0}


def solve(z, low, mark, cv):
    s = (60 - mark) / TABLE[round(0.5 - low / 100, 3)]
    return z == -2, abs(s / 60 - cv) < 1e-9


def check(z, low, mark, cv):
    s = cv * 60
    below = 50 * (1 + math.erf((mark - 60) / s / math.sqrt(2)))
    return (60 - 2 * s - 60) / s == z, abs(below - low) < 0.1
