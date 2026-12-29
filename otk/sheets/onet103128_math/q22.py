"""ข้อ 22 — 120 + 110 + 130 − 60 − 70 − 50 + x = 200 gives x = 20 who like all three; sport only is 130 − 70 − 50 + 20 = 30.

Every one of the 200 students is taken to like at least one of the three. ``check`` tries every x."""
PARAMS = {'total': 200, 'read': 120, 'film': 110, 'sport': 130, 'rf': 60, 'rs': 70, 'fs': 50}
ANSWER = 30
VARIANTS = [{'total': 190}, {'sport': 125}]


def solve(total=200, read=120, film=110, sport=130, rf=60, rs=70, fs=50):
    return total - (read + film - rf)      # sport only is what the union of the other two leaves


def check(total=200, read=120, film=110, sport=130, rf=60, rs=70, fs=50):
    for x in range(min(rf, rs, fs) + 1):
        parts = [read - rf - rs + x, film - rf - fs + x, sport - rs - fs + x, rf - x, rs - x, fs - x, x]
        if min(parts) >= 0 and sum(parts) == total:
            return parts[2]
    raise ValueError('no fit')
