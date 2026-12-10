"""ข้อ 23–24: ∫₋₁²f = F, ∫₀⁻¹f = K, ∫₋₁²g = G (F = 5, K = −3, G = 4).

``witness`` builds concrete functions with these integrals — f = α on [−1, 0), β on [0, 2]; g = γ — so the check integrates
real functions by Gauss quadrature instead of applying the integral rules.
"""


def witness(F, K, G):
    alpha = -K               # ∫₋₁⁰ f = −∫₀⁻¹ f = −K over a unit interval
    beta = (F + K) / 2       # ∫₀² f = F − ∫₋₁⁰ f = F + K, over length 2
    gamma = G / 3

    def f(x):
        return alpha if x < 0 else beta

    def g(x):
        return gamma

    return f, g
