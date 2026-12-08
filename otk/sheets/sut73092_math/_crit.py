"""Critical points by Newton's method from a grid, classified by a finite-difference Hessian (checks only)."""

import numpy as np


def grad(f, x, y, h=1e-6):
    return np.array([(f(x + h, y) - f(x - h, y)) / (2 * h), (f(x, y + h) - f(x, y - h)) / (2 * h)])


def hessian(f, x, y, h=1e-4):
    fxx = (f(x + h, y) - 2 * f(x, y) + f(x - h, y)) / h ** 2
    fyy = (f(x, y + h) - 2 * f(x, y) + f(x, y - h)) / h ** 2
    fxy = (f(x + h, y + h) - f(x + h, y - h) - f(x - h, y + h) + f(x - h, y - h)) / (4 * h * h)
    return fxx, fyy, fxy


def critical_points(f, span=3.0, count=9):
    found = []
    for x0 in np.linspace(-span, span, count):
        for y0 in np.linspace(-span, span, count):
            p = np.array([x0, y0])
            for _ in range(60):
                g = grad(f, *p)
                fxx, fyy, fxy = hessian(f, *p, h=1e-3)
                jac = np.array([[fxx, fxy], [fxy, fyy]])
                if abs(np.linalg.det(jac)) < 1e-12:
                    break
                p = p - np.linalg.solve(jac, g)
                if np.max(np.abs(p)) > 50:
                    break
            if np.max(np.abs(p)) < 50 and np.max(np.abs(grad(f, *p))) < 1e-7:
                if not any(np.hypot(*(p - q)) < 1e-5 for q in found):
                    found.append(p)
    return found
