"""ข้อ 35 — Equal rates do not give equal numbers, since the labour force can change; 4.29 แสน / 1.1% = 39 ล้าน, so only (ข) is right.

``same_force`` says that the labour force of the South is known not to change. The answer lists the right statements.
``check`` multiplies back and tries two labour forces."""
PARAMS = {'jobless': 429000, 'rate': 1.1, 'claim': 39, 'same_force': False}
ANSWER = 'ข'
VARIANTS = [{'same_force': True}, {'jobless': 528000}]


def solve(jobless=429000, rate=1.1, claim=39, same_force=False):
    true = ['ก'] if same_force else []
    if round(jobless / (rate / 100) / 1e6) == claim:
        true.append('ข')
    return ', '.join(true) or 'ไม่มี'


def check(jobless=429000, rate=1.1, claim=39, same_force=False):
    south = [(5.0, 5.0)] if same_force else [(5.0, 5.0), (5.0, 5.2)]      # millions in the labour force, two years
    true = ['ก'] if all(abs(a * 1.0 - b * 1.0) < 1e-9 for a, b in south) else []
    if abs(claim * 1e6 * rate / 100 - jobless) < 0.5e6 * rate / 100:
        true.append('ข')
    return ', '.join(true) or 'ไม่มี'
