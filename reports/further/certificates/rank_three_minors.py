# /// script
# dependencies = ["numpy"]
# ///
import itertools as it, math, numpy as np


def f(n, h, X, l):
    X = X + ([0] if n == 7 else []) + [-i for i in X[::-1]]
    P = [1]
    Q = [1]
    for k, c in enumerate(h, 1):
        a = []
        m = 1000000
        for I in it.combinations(range(n), k):
            v = sum(X[i] for i in I) * l
            m = min(m, v)
            w = math.prod(math.comb(n - 1, i) for i in I) * math.prod(
                (i - j) ** 2 for i, j in it.combinations(I, 2)
            )
            a.append((sum(I) - k * (k - 1) // 2, w, v))
        R = np.zeros(k * (n - k) + 1, dtype=object)
        for d, w, v in a:
            assert w % a[0][1] == 0
            R[d] += (w // a[0][1]) << (v - m)
        for _ in range(abs(c)):
            if c > 0:
                P = np.convolve(P, R)
            else:
                Q = np.convolve(Q, R)
    D = P * Q[0] - Q * P[0]
    print(n, h, X, l, len(D), sum(D < 0), sum(D == 0), D[1] > 0, D[-2] > 0)


for l in (1, 2, 3, 4, 5, 8, 12, 16, 20, 25, 32):
    f(6, [-16, 1, 8], [0, -8, 9], l)
    f(7, [1, 15, -13], [-2, 3, 0], l)
