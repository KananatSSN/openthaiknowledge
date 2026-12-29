"""ข้อ 22 — f jumps from −1 to 1 at 0, so g ∘ f is continuous exactly when g(−1) and g(1) agree; x³ gives −1 and 1.

``power`` is the power in choice 4. The answer lists the choices that are not continuous. ``check`` compares values on
the two sides of 0."""
PARAMS = {'power': 3}
ANSWER = '4'
VARIANTS = [{'power': 2}]


def solve(power=3):
    # one-sided limits of g(f(x)): choice 1 gives 1, 1; choice 2 gives x → 0, 0; choice 3 gives 0, 0
    sides = [(1, 1), (0, 0), (0, 0), ((-1) ** power, 1)]
    return ', '.join(str(i) for i, (a, b) in enumerate(sides, 1) if a != b) or 'ไม่มี'


def check(power=3):
    def f(x):
        return x + 1 if x >= 0 else x - 1
    gs = (lambda u: 1, lambda u: u - 1 if u >= 1 else u + 1,
          lambda u: (u - 1) ** 2 if u >= 1 else (u + 1) ** 2, lambda u: u ** power)
    h = 1e-9
    return ', '.join(str(i) for i, g in enumerate(gs, 1) if abs(g(f(-h)) - g(f(0))) > 1e-6
                     or abs(g(f(h)) - g(f(0))) > 1e-6) or 'ไม่มี'
