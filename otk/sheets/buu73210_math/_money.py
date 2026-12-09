"""Independent routes for the money items: period-by-period simulation of balances, and bisection for an unknown rate,
principal or time. The ``solve`` functions use the closed formulas on the paper's formula sheet instead."""


def grow(principal, rate, periods):
    """Compound period by period."""
    b = principal
    for _ in range(periods):
        b += b * rate
    return b


def deposits(payment, rate, periods):
    """Balance just after the last of ``periods`` end-of-period deposits."""
    b = 0.0
    for _ in range(periods):
        b += b * rate
        b += payment
    return b


def loan_balance(principal, payment, rate, periods):
    """Balance owed after ``periods`` end-of-period payments."""
    b = principal
    for _ in range(periods):
        b += b * rate - payment
    return b


def bisect(f, lo, hi, n=200):
    flo = f(lo)
    for _ in range(n):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2
