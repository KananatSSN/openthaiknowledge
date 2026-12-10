"""Numerics for TPhO 2569 theory problem 3 (a four-wing boomerang).

Wing k lies along u_k = (sin t_k, cos t_k) with t_k = theta + k pi/2, the
centre of mass moves at v along x and the boomerang spins at omega. A strip at
distance r on wing k meets the air with transverse speed omega r + v cos t_k
(the part of the air speed perpendicular to the wing), and its lift is normal
to the plane: dF = (1/2) C rho v_t^2 (beta l) dr.
"""

from math import cos, pi, sin, sqrt

G = 9.8


def simpson(f, a, b, n=400):
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        total += (4 if i % 2 else 2) * f(a + i * h)
    return total * h / 3


def inertia(mass, length, beta, n=200):
    """Moment of inertia about the hub by integrating r^2 dm over four plates."""
    width = beta * length
    sigma = mass / 4 / (width * length)
    # One plate from s = 0..l along its axis and t = -w/2..w/2 across it.
    one = simpson(lambda s: simpson(lambda t: sigma * (s * s + t * t), -width / 2, width / 2, n), 0, length, n)
    return 4 * one


def transverse(v, omega, theta_k, r):
    """Air speed perpendicular to wing k at radius r, from the velocity vectors."""
    axis = (sin(theta_k), cos(theta_k))
    normal = (cos(theta_k), -sin(theta_k))  # direction of omega x r for this spin
    velocity = (v + omega * r * normal[0], omega * r * normal[1])
    along = velocity[0] * axis[0] + velocity[1] * axis[1]
    speed2 = velocity[0] ** 2 + velocity[1] ** 2
    return sqrt(max(speed2 - along * along, 0.0)) * (1 if velocity[0] * normal[0] + velocity[1] * normal[1] >= 0 else -1)


def lift_and_torque(rho, c_lift, beta, length, omega, v, theta=0.3):
    """Net lift (normal to the plane) and the in-plane torque vector about the hub."""
    force, tx, ty = 0.0, 0.0, 0.0
    for k in range(4):
        tk = theta + k * pi / 2

        def strip(r):
            return 0.5 * c_lift * rho * transverse(v, omega, tk, r) ** 2 * beta * length

        force += simpson(strip, 0, length)
        moment = simpson(lambda r: r * strip(r), 0, length)
        # r u_k x z = (cos t_k, -sin t_k, 0)
        tx += moment * cos(tk)
        ty -= moment * sin(tk)
    return force, (tx, ty)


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
