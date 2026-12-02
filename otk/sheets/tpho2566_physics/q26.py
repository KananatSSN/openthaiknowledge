"""Theory 3 e: ระดับสูงสุดจากการเติมสปิน. SI units; numerical adaptation."""


def solve(count=4):
    return (count + 1) // 2


def check(count=4):
    states = [(level, spin) for level in range(1, count + 1) for spin in (-1, 1)]
    return max(level for level, spin in states[:count])


PARAMS = {"count": 4}
VARIANTS = [{"count": 1}, {"count": 6}, {"count": 9}]
TOL = 1e-8
ANSWER = 2
