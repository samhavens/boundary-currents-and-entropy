# Who reaches the boundary?

The main file is Cuff.tex. Run the commands from this directory with TeX Live, latexmk, Python and uv available. The two vector figures are included.

    latexmk -pdf -interaction=nonstopmode -halt-on-error Cuff.tex
    uv run verify_bending.py
    uv run verify.py

The first check uses exact integers to certify the 56 interpolation values of the angle polynomial in Section 23. The interpolation proof is on page 74. The second check uses high precision floating point for the original two pants triples. Its saved output is in checked.txt. Neither program verifies the general dynamical arguments.
