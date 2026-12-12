# /// script
# dependencies = []
# ///
from fractions import Fraction as Q


def run(n, A, d, h):
    S = {tuple(int(i == j) for i in range(n)) for j in range(n)}
    while True:
        T = S.copy()
        for v in S:
            for i in range(n):
                w = list(v)
                w[i] -= sum(v[j] * A[j][i] for j in range(n))
                T.add(tuple(w))
        if len(S) == len(T):
            break
        S = T
    h = list(map(Q, h))
    y = [sum(h[j] * A[j][i] for j in range(n)) for i in range(n)]
    dot = lambda v, w: sum(a * b for a, b in zip(v, w))
    assert sum(h) == dot(d, h) == 0
    assert len(S) == {4: 48, 6: 72, 7: 126, 8: 240}[n]
    print(n, len(S), y)
    for s in (1, -1):
        q = sorted(
            {Q(0)}
            | {Q(-s * dot(v, d), sum(v)) for v in S if -s * dot(v, d) * sum(v) > 0}
        )
        v = []
        for u in q:
            x = [u + s * i for i in d]
            while min(x) < 0:
                i = x.index(min(x))
                x = [x[j] - x[i] * A[j][i] for j in range(n)]
            v.append(dot(x, h))
        assert min(v[:-1]) > 0 and v[-1] == 0
        print(s, q[-1], min(v[:-1]), v[-1])


run(
    4,
    [[2, -1, 0, 0], [-1, 2, -2, 0], [0, -1, 2, -1], [0, 0, -1, 2]],
    [-3, 0, -1, 1],
    [1, 0, -2, 1],
)
for n, d, h in [
    (6, [1, -1, 0, -1, 1, -3], [1, -2, 0, -2, 1, 2]),
    (7, [-1, 2, -1, 0, 1, -2, 0], [15, 30, -3, -36, -8, 20, -18]),
    (8, [2, -1, 0, 0, 1, -2, 1, 0], [6, 3, 0, -3, -6, 2, 1, -3]),
]:
    A = [
        [2 * int(i == j) - int(abs(i - j) == 1 and max(i, j) < n - 1) for j in range(n)]
        for i in range(n)
    ]
    A[n - 4][n - 1] = A[n - 1][n - 4] = -1
    run(n, A, d, h)
