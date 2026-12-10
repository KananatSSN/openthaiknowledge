"""Shared numerics for TPhO 2569 theory problem 1 (finite-time heat engines)."""

R = 8.314


def simpson(f, a, b, n=2000):
    """Composite Simpson integral of f on [a, b] (n even)."""
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        total += (4 if i % 2 else 2) * f(a + i * h)
    return total * h / 3


def bisect(f, lo, hi, steps=200):
    """Root of f on [lo, hi], given a sign change."""
    flo = f(lo)
    for _ in range(steps):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


def maximise(f, lo, hi, steps=300):
    """Golden-section maximum of a unimodal f on [lo, hi]; returns x."""
    ratio = (5 ** 0.5 - 1) / 2
    a, b = lo, hi
    for _ in range(steps):
        c, d = b - ratio * (b - a), a + ratio * (b - a)
        if f(c) > f(d):
            b = d
        else:
            a = c
    return (a + b) / 2


def cycle_work(t_hot, t_cold, alpha, gamma=5 / 3, v_a=1.0):
    """Work of one mole's Carnot cycle from p dV on all four legs."""
    k = 1 / (gamma - 1)
    v_b = alpha * v_a
    v_c = v_b * (t_hot / t_cold) ** k
    v_d = v_a * (t_hot / t_cold) ** k
    hot = simpson(lambda v: R * t_hot / v, v_a, v_b)
    cold = simpson(lambda v: R * t_cold / v, v_d, v_c)
    # Adiabats: W = -dU = Cv (T_start - T_end); they cancel over the cycle.
    cv = k * R
    return hot + cv * (t_hot - t_cold) - cold + cv * (t_cold - t_hot)
