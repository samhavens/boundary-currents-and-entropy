# Further research and calculations

These AI-generated drafts are here for scrutiny. Their proofs and novelty remain unverified. For a short introduction, start with [the four notes](../../README.md).

## Geometry

- [Exact gluing and exposed faces of multi-Fuchsian length cones](gluing/multi-fuchsian-cones.pdf) · 23 pages · [TeX](gluing/multi-fuchsian-cones.tex). When does gluing introduce new equality cases for length inequalities?
- [An exceptional segment in dimension seven](exceptional-segment.md). A proposed exposed face carried by a split $G_2$ subgroup, with positive entropy away from the principal ray.
- [Maximal principal subgroups](principal-subgroups.md). A proposed integral counterexample to finiteness up to conjugacy. Finite generation in the general case remains open here.
- [Unfinished arguments](open-directions.md). Dimension four, immersed subgroups, other split groups and a possible obstruction for partial Anosov representations.

## Related questions

- [Boundary regularity](boundary-regularity.md). On how large a subset of the circle can a boundary conjugacy agree with a smooth map?
- [Counting nearly optimal solutions](near-optimal-counts.md). How does the entropy of strings or geodesics change when a small error is allowed?
- [Optimal switching](switching.md). How complicated can a sequence of matrices be if it maximizes growth?

## Reproduce the calculations

Run these commands from the repository root with uv and TeX Live. The scripts specify their own Python dependencies.

```sh
set -e
for file in reports/further/certificates/*.py; do
    uv run "$file"
done
(cd reports/further/gluing && latexmk -pdf -interaction=nonstopmode -halt-on-error multi-fuchsian-cones.tex)
```

All eight scripts ran twice with matching output in the test environment. The gluing paper compiled from the included source. These checks cover finite computations and document preparation. The geometric arguments require expert review.

| Script | Scope |
| --- | --- |
| [Angular search](certificates/calc_hr.py) | Floating-point search for promising bends. QR basis signs can vary. |
| [Interpolation](certificates/calc_hr2.py) | Fits four angular coefficients as functions of dimension and bend parameter. |
| [General angle](certificates/general_angle.py) | Symbolic calculation of special cases and the coefficient table for comparison with the [manuscript check](../../manuscript/verify_bending.py). |
| [Six points](certificates/six_points.py) | Asserts the exact nine entries in the [immersed subgroup test](open-directions.md#an-immersed-subgroup). |
| [Weyl walls](certificates/weyl_walls.py) | Asserts root counts and exact signs at all the specified exceptional Weyl chamber crossings. |
| [Exceptional coefficients](certificates/exceptional_coefficients.py) | Checks positivity of four polynomials by exact Bernstein subdivision. The displayed minimum is rounded. |
| [Classical polynomials](certificates/odd_polynomials.py) | Tests nonnegativity of the interpolated polynomial after subdivision. A general interpolation identity needs proof. |
| [Rank-three minors](certificates/rank_three_minors.py) | Counts negative and zero coefficients by integer convolution. Negative coefficients persist in dimension six. |
