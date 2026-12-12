# Who reaches the boundary?

How much freedom can a geodesic have when its length vector lies on the boundary of a limit cone?

These are AI-assisted research drafts for expert review. The arguments have not been externally refereed. No priority claim is made.

## Four short notes

| Note | Pages | Question |
|---|---:|---|
| [A corner with almost full entropy](pdf/01-corner.pdf) | 4 | Can bending a surface create a single exposed direction that keeps almost all its entropy? |
| [Growth without an ergodic measure](pdf/02-growth.pdf) | 2 | How can exponentially many curves approach a direction whose only ergodic realizer is a periodic cuff? |
| [Two sides of one cuff](pdf/03-cuff.pdf) | 2 | Can infinitely many straight edges and a strictly convex arc meet at a simple curve? |
| [Which rays carry entropy?](pdf/04-rays.pdf) | 2 | Why should positive entropy on an extreme ray force all simple roots to agree? |

The [full manuscript](pdf/manuscript.pdf) gives the longer proposed proofs. Pages 72–79 cover the bend and the exceptional segment in dimension seven. Page 54 flags a boundary case of strict concavity that needs independent review. The [working reports](reports/) include alternative arguments and a [separate check of the bend](reports/bending.md).

[Further research and calculations](reports/further/) includes a standalone gluing paper, five exploratory drafts, unfinished arguments and eight scripts.

## Reproduce the results

With TeX Live, latexmk and uv installed, run the following from the repository root.

```sh
(cd manuscript && latexmk -pdf -interaction=nonstopmode -halt-on-error Cuff.tex)
(cd notes && latexmk -pdf -interaction=nonstopmode -halt-on-error note1.tex note2.tex note3.tex note4.tex)
uv run manuscript/verify_bending.py
uv run manuscript/verify.py
```

The [integer calculation](manuscript/verify_bending.py) checks the 56 interpolation points used in the proof on page 74. The [high-precision checks](manuscript/verify.py) test the pants examples at two precisions. The general entropy arguments require mathematical review.

The figures are included. To regenerate them, run `uv run --with reportlab coverfig.py` and `uv run --with reportlab diagrams.py` inside `manuscript`. Copy the resulting `two-sides.pdf` into `notes` when updating the third note.
