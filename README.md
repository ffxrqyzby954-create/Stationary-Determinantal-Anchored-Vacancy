# The anchored vacancy threshold for stationary determinantal processes on real hyperbolic space

Zhouding Liu · 27 December 2026 · AI-assisted preprint, without independent peer review.

[Manuscript](Vacancy.pdf) · [LaTeX](Vacancy.tex) · [Search metadata](result.json) · [Finite checks](check.py)

## Source and statement

Benjamini, Krauz and Paquette, Question 1.4, especially formula (8). Does any stationary determinantal process satisfy anchored p-exponential vacancy for p greater than one? The numbering follows the [longer preprint](https://arxiv.org/abs/2008.01063) associated with [Probability Theory and Related Fields 181 (2021), 197–209](https://doi.org/10.1007/s00440-021-01076-y).

No in the usual Hermitian positive contraction setting. In all dimensions d >= 2 and at any positive finite intensity, the threshold is exactly p < 1. The negative log of the void probability is little-oh of radius times volume. The law is assumed invariant, allowing a nontrivial phase in the planar kernel.

## Scope and proof

The main theorem uses the conventional locally trace class Hermitian determinantal model. It includes projection kernels. The proof lifts the symmetry of the correlation functions to a homogeneous line bundle, uses the Jacobi transform and a finite-radius uncertainty estimate, and excludes a state at eigenvalue one supported in a horoball.

Section 6 separates the power of the total count in display (7) from a sum of cellwise powers. For the latter, the sharp Berezin threshold uses the [companion paper on overcrowding](https://github.com/ffxrqyzby954-create/Hyperbolic-Berezin-Overcrowding-Capacity). The vacancy theorem is independent of that paper.

Run python3 check.py for finite diagnostics. They cannot verify the infinite statements. Run pdflatex twice on Vacancy.tex to rebuild.
