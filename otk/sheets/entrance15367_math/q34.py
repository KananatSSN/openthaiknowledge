"""ข้อ 34 — ก has 68 + 5 = 73, so ข has 65; the mean is now 60: z = 0.5.

``check`` moves two marks with that mean and deviation up by 5."""
PARAMS = {'z': 1.3, 'less': 8}
ANSWER = '65, 0.5'
VARIANTS = [{'z': 0.8}, {'less': 13}]


def solve(z=1.3, less=8):
    return f'{55 + 10 * z + 5 - less:g}, {z - less / 10:g}'


def check(z=1.3, less=8):
    marks = [45 + 5, 65 + 5]                    # mean 55 and deviation 10 before the 5 marks
    m = sum(marks) / 2
    s = (sum((x - m) ** 2 for x in marks) / 2) ** 0.5
    b = 55 + z * 10 + 5 - less
    return f'{b:g}, {(b - m) / s:g}'
