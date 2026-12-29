"""ข้อ 20 — Both marks need z ≥ 2: ไกร has 2 and 20/9; เขต has 2.5 and 1; คณิณ has 0.5 and 2: only ไกร.

``check`` compares the marks with the mean plus z standard deviations."""
PARAMS = {'z': 2}
ANSWER = 'ไกร'
VARIANTS = [{'z': 1}]
MARKS = {'ไกร': (76, 95), 'เขต': (78, 84), 'คณิณ': (70, 93)}


def solve(z=2):
    return ', '.join(k for k, (m, e) in MARKS.items() if min((m - 68) / 4, (e - 75) / 9) >= z)


def check(z=2):
    return ', '.join(k for k, (m, e) in MARKS.items() if m >= 68 + 4 * z and e >= 75 + 9 * z)
