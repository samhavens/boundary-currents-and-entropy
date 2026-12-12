# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Exploratory angular grid search for candidate bends. Signs in the QR basis may vary."""

import numpy as np
from scipy.linalg import expm

for d in range(5, 16):
    n = d - 1
    j = np.arange(d)
    m = n - 2 * j
    M = np.diag(m)
    E = np.diag(np.sqrt((n - j[:-1]) * (j[:-1] + 1)), 1)
    L = E - E.T
    Q = np.linalg.qr(m[:, None].astype(float) ** np.arange(5))[0]
    h = Q[:, 3]
    K = np.triu(h[:, None] - h[None, :], 1)
    theta = np.linspace(0.001, np.pi / 2, 101)
    R = expm(theta[:, None, None] * L / 2)
    X = (R * Q[:, 2]) @ R.transpose(0, 2, 1)
    Y = (R * Q[:, 4]) @ R.transpose(0, 2, 1)
    T = (
        np.stack(
            [np.sum(K * Z, axis=(1, 2)) for Z in [X * X, 2 * X * Y, Y * Y]], axis=1
        )
        / np.sin(theta[:, None]) ** 2
    )
    coeff = np.polynomial.polynomial.polyfit(np.cos(theta) ** 2, T, 3).T
    t = np.linspace(-10, 10, 2001)
    V = T @ np.stack([t * t, t, np.ones_like(t)])
    A = t[(V.min(0) > 1e-8) | (V.max(0) < -1e-8)]
    print(d, np.round(coeff, 4), A[:2], A[-2:])
