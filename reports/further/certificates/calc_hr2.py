# /// script
# dependencies = ["sympy"]
# ///
"""Interpolate the four angular coefficients in arbitrary dimension and bend parameter."""

import sympy as S

d, x, a = S.symbols("d x a")


def get(n, t, b):
    m = [n - 1 - 2 * i for i in range(n)]
    M = S.diag(*m) * t
    for i in range(n - 1):
        M[i, i + 1] = i + 1
        M[i + 1, i] = n - 1 - i
    H = [5 * z**3 - (3 * n * n - 7) * z for z in m]
    B = M**4 + b * (1 + t * t) * M**2
    return sum(
        (H[i] - H[j]) * B[i, j] * B[j, i] for i in range(n) for j in range(i + 1, n)
    )


def interp(l, v, k):
    Y = S.zeros(len(l))
    u = S.zeros(len(l), 1)
    for i, (j, z) in enumerate(l):
        u[i] = z
        for r in range(len(l)):
            Y[i, r] = j**r
    return list(Y.inv() * u)


R = []
for n in range(1, 15):
    T = [interp([(t * t, get(n, t, b)) for t in range(4)], x, 3) for b in [0, 1, -1]]
    R.append(
        [
            T[0][r]
            + (T[1][r] - T[2][r]) * a / 2
            + (T[1][r] + T[2][r] - 2 * T[0][r]) * a * a / 2
            for r in range(4)
        ]
    )
for r in range(4):
    v = interp([(i + 1, z[r]) for i, z in enumerate(R)], d, 12)
    print(S.factor(sum(d**j * u for j, u in enumerate(v))))
