"""Theory 1 g: endoreversible power P = k T_H eta'(eta - eta') / (4 (1 - eta')). k in W/K."""

from ._engine import bisect


def solve(k=10.0, t_hot=600.0, t_cold=300.0, eta_cycle=0.25):
    eta = 1 - t_cold / t_hot
    return k * t_hot * eta_cycle * (eta - eta_cycle) / (4 * (1 - eta_cycle))


def check(k=10.0, t_hot=600.0, t_cold=300.0, eta_cycle=0.25):
    # Unknown working temperature T_H'; T_C' = (1 - eta') T_H' (internally reversible).
    # Heat flows over equal times dt: Q_C/Q_H must equal T_C'/T_H'.
    def residual(th):
        tc = (1 - eta_cycle) * th
        return k * (tc - t_cold) - (1 - eta_cycle) * k * (t_hot - th)

    th = bisect(residual, t_cold / (1 - eta_cycle), t_hot)
    tc = (1 - eta_cycle) * th
    q_hot, q_cold = k * (t_hot - th), k * (tc - t_cold)
    return (q_hot - q_cold) / 2  # one cycle lasts 2 dt; adiabats take no time


PARAMS = {"k": 10.0, "t_hot": 600.0, "t_cold": 300.0, "eta_cycle": 0.25}
VARIANTS = [
    {"k": 5.0, "t_hot": 800.0, "t_cold": 300.0, "eta_cycle": 0.3},
    {"k": 20.0, "t_hot": 500.0, "t_cold": 350.0, "eta_cycle": 0.1},
    {"k": 2.0, "t_hot": 1000.0, "t_cold": 250.0, "eta_cycle": 0.5},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
