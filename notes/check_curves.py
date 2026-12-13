# /// script
# dependencies = ["mpmath==1.3.0"]
# ///
"""Numerical checks of (4) on reflected pants words at two working precisions.

Run with uv run notes/check_curves.py. The holonomy on the left of (4)
is computed directly from signed side generators, without any exterior powers.
Both interior cuffs of the pants have length 1. They can be glued to make Y.
The tests sample, but cannot certify, the estimates for all codes.
"""

from math import comb

from mpmath import mp
from verify_spectrum import law


def fourth(g):
    """Columns are images of the monomials in the symmetric fourth power."""
    a, b, c, d = list(g)
    return mp.matrix(
        [
            [
                sum(
                    comb(4 - j, i - r)
                    * comb(j, r)
                    * a ** (4 - j - i + r)
                    * c ** (i - r)
                    * b ** (j - r)
                    * d**r
                    for r in range(max(0, i + j - 4), min(i, j) + 1)
                )
                for j in range(5)
            ]
            for i in range(5)
        ]
    )


def shift(u):
    return mp.diag([mp.exp(u / 2), mp.exp(-u / 2)])


def site(u, t):
    total = 0
    for k, weight in enumerate((-3, 2, 2, -3), start=1):
        n = k * (5 - k)
        terms = [
            p * mp.exp((n / 2 - a) * u + t * (x + mp.mpf(136) * k / 5))
            for a, x, p in law(k)
        ]
        total += weight * mp.log(mp.fsum(terms) / 2**n)
    return total


def perpendicular(g):
    """Recover d, a, b from g = +/- shift(a) V(d) half_turn shift(b)."""
    w, x, y, z = list(g)
    assert w * y > 0 and x * z > 0 and w * x < 0
    d = 2 * mp.asinh(mp.sqrt(-w * z))
    total, difference = mp.log(-w / z), mp.log(-x / y)
    return d, (total + difference) / 2, (total - difference) / 2


def test(length, bend, turns, precision):
    with mp.workdps(precision):
        L, t = mp.mpf(length), mp.mpf(bend)
        d = 2 * mp.asinh(mp.cosh(mp.mpf("0.5")) / mp.sinh(L / 4))
        c, s = mp.cosh(d / 2), mp.sinh(d / 2)
        h = mp.matrix([[c, s], [s, c]]) * shift(-L / 2) * mp.matrix([[0, -1], [1, 0]])
        reflection = mp.diag([1, -1])
        bend_matrix = mp.diag([mp.exp(t * x) for x in (-16, -52, 0, -52, -16)])
        inverse = bend_matrix**-1
        assert len(turns) % 2 == 0
        original = mp.eye(2)
        deformed = mp.eye(5)
        # Integers use the basic arc. A pair (winding, power) uses h**power.
        arcs = []
        for i, step in enumerate(turns):
            n, power = (step, 1) if isinstance(step, int) else step
            g = shift(n * L) * h**power
            arcs.append(perpendicular(g))
            if i % 2:
                g = reflection * g * reflection
                deformed = deformed * bend_matrix * fourth(g) * inverse
            else:
                deformed = deformed * fourth(g)
            original = original * g

        ell = 2 * mp.acosh(abs(original[0, 0] + original[1, 1]) / 2)
        eigen = mp.eig(deformed, left=False, right=False)
        assert all(
            mp.re(x) > 0 and abs(mp.im(x)) < abs(x) * mp.mpf("1e-40") for x in eigen
        )
        logs = sorted((mp.log(abs(x)) for x in eigen), reverse=True)
        assert abs(sum(logs)) < mp.mpf("1e-40")
        defect = -logs[0] + 2 * logs[1] - 2 * logs[3] + logs[4]
        displacements = [a + arcs[i - 1][2] for i, (_, a, _) in enumerate(arcs)]
        z = [mp.exp(-abs(u)) for u in displacements]
        r = [mp.exp(-d) for d, _, _ in arcs]
        interaction = sum((r[i - 1] + r[i]) * weight for i, weight in enumerate(z))
        leading = sum(site(u, t) for u in displacements)
        base = sum(d for d, _, _ in arcs) + sum(
            2 * mp.log(mp.cosh(u / 2)) for u in displacements
        )
        assert defect > 0 and leading > 0
        assert abs(ell - base) < 3 * sum(r)
        return defect, leading, abs(defect - leading) / (t**2 * interaction)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    cases = [
        ("0.25", "0.001", [0, -1]),
        ("0.25", "-0.001", [11, -30, 1, 83]),
        ("0.0625", "0.00001", [0, -7, 177, 5, 23, -60, 9, 81]),
        ("0.015625", "0.001", [0, -1]),
        ("0.125", "0.000001", [240, -267]),
        ("0.125", "0.0001", [(14, 2), (5, -1), (-130, 3), 91, (-6, -2), 0]),
        (
            "0.125",
            "-0.0002",
            [0, 1, -1, -18, 100, 3, -33, 4, 5, -6, 77, 9, -9, 0, 24, -91],
        ),
    ]
    print("cuff   sites   defect   sum_of_sites   scaled_error")
    for L, t, word in cases:
        coarse = test(L, t, word, 620)
        fine = test(L, t, word, 740)
        with mp.workdps(60):
            assert all(
                mp.almosteq(x, y, rel_eps=mp.mpf("1e-35")) for x, y in zip(coarse, fine)
            )
            assert abs(fine[0] / fine[1] - 1) < mp.mpf("0.05")
        print(L, len(word), *(mp.nstr(value, 11) for value in fine), flush=True)
