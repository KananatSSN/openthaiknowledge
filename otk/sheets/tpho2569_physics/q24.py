"""Theory 3 g: L is normal to the boomerang's plane; the net torque lies in the plane along the line of v (choice index)."""

from math import atan2, degrees

from ._boomerang import lift_and_torque

OPTIONS = ("L_normal_torque_along_v", "L_normal_torque_normal", "L_normal_torque_across_v", "L_in_plane_torque_along_v")


def solve(omega=60.0, v=20.0):
    return OPTIONS.index("L_normal_torque_along_v")


def check(omega=60.0, v=20.0):
    # Spin is about the plane's normal, so L is along it. The torque is the sum of
    # in-plane vectors (no normal part); find its angle from the x axis (v).
    _, (tx, ty) = lift_and_torque(1.2, 0.5, 0.2, 0.15, omega, v, theta=0.4)
    angle = degrees(atan2(ty, tx)) % 180
    along_v = min(angle, 180 - angle) < 1e-6
    return OPTIONS.index("L_normal_torque_along_v" if along_v else "L_normal_torque_across_v")


PARAMS = {"omega": 60.0, "v": 20.0}
VARIANTS = [{"omega": 50.0, "v": 15.0}, {"omega": 80.0, "v": 25.0}, {"omega": 40.0, "v": 10.0}]
ANSWER = solve(**PARAMS)
