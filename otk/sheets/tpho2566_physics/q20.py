"""Theory 2 j: ค่าคงที่เวอร์เดต์ของแก้ว. Authored numerical adaptation; see sheet metadata for conventions."""

from math import sqrt, pi


def solve(
    wavelength=510.0, anomaly=0.788, ratio=175882000000.0, light=300000000.0, resonance=1.95e16
):
    return (
        anomaly
        * ratio
        / (2 * light)
        * (1.265 * wavelength**2 / (wavelength**2 - 96.65**2))
        / sqrt(1 + 1.265 * wavelength**2 / (wavelength**2 - 96.65**2))
        * (2 * pi * light / (wavelength * 1e-9)) ** 2
        / (resonance**2 - (2 * pi * light / (wavelength * 1e-9)) ** 2)
    )


def check(
    wavelength=510.0, anomaly=0.788, ratio=175882000000.0, light=300000000.0, resonance=1.95e16
):
    # Exact two-mode oscillator response; extract rotation per unit field.
    lam = wavelength * 1e-9
    omega = 2 * pi * light / lam
    susceptibility = 1.265 * wavelength**2 / (wavelength**2 - 96.65**2)
    delta = resonance**2 - omega**2
    field = 0.01
    nl = sqrt(1 + susceptibility * delta / (delta - ratio * field * omega))
    nr = sqrt(1 + susceptibility * delta / (delta + ratio * field * omega))
    return anomaly * pi * (nl - nr) / (lam * field)


PARAMS = {
    "wavelength": 510.0,
    "anomaly": 0.788,
    "ratio": 175882000000.0,
    "light": 300000000.0,
    "resonance": 1.95e16,
}
VARIANTS = [
    {
        "wavelength": 357.0,
        "anomaly": 0.788,
        "ratio": 175882000000.0,
        "light": 300000000.0,
        "resonance": 1.95e16,
    },
    {
        "wavelength": 612.0,
        "anomaly": 0.788,
        "ratio": 175882000000.0,
        "light": 300000000.0,
        "resonance": 1.95e16,
    },
    {
        "wavelength": 765.0,
        "anomaly": 0.788,
        "ratio": 175882000000.0,
        "light": 300000000.0,
        "resonance": 1.95e16,
    },
]
TOL = 1e-05
ANSWER = 7.42757890210026
