# Maximal principal subgroups of integral Hitchin surfaces

> **Unreviewed working paper.** This is an AI-generated mathematical proposal. The conclusions below are the draft’s claims. They have not been independently established. See the [research index](README.md) for scope and open questions.

There is a counterexample to finiteness up to conjugacy, already in $\mathrm{PSL}_3(\mathbb R)$. It works for **non-elementary** principal restriction subgroups. In the counterexample, every maximal principal restriction subgroup is finitely generated.

I also obtain the proposed bending construction for every $n\geq5$, including the uniform estimate at grazing crossings. Its exposed face is exactly the principal ray.

The remaining gap is finite generation for an arbitrary Zariski-dense Hitchin surface without an arithmetic hypothesis.

## 1. Principal restriction subgroups and rational normal curves

Write $\Gamma=\pi_1(S)$, and let $\rho$ be a Hitchin representation with Frenet flag curve $\xi$. For a rational normal curve $C\subset\mathbb P^{n-1}$, put
$$
\Gamma_C=\{\gamma\in\Gamma:\rho(\gamma)C=C\}.
$$
Here and below, when necessary, take the subgroup preserving the orientation of $C$.

The projective stabilizer of $C$ is the principal $\mathrm{PGL}_2$. If a non-elementary subgroup $\Delta$ is principal, its preserved rational normal curve is unique. Indeed, its image is Zariski dense in its principal group, and that group has a unique closed projective orbit.

Furthermore,
$$
\xi(x)=\operatorname{Osc}_C(\xi^1(x))
\qquad(x\in\Lambda\Delta).
$$
This follows first at attracting fixed points from the principal weight decomposition, and then everywhere by continuity.

Thus the non-elementary maximal principal subgroups are precisely the corresponding full stabilizers. In rank three the curves $C$ are nonsingular conics, and the flags consist of points and their tangent lines.

This gives a useful compactness criterion.

**Lemma.** If the orbit of the preserved conic $C$ is locally finite in the space of nonsingular real conics, then $\Gamma_C$ is finitely generated.

To prove it, identify the boundary of the surface group with the circle at infinity of an auxiliary hyperbolic metric. Normalize triples of distinct points of $\Lambda\Gamma_C$ by elements of $\Gamma$ into a compact family of distinct triples.

Their Frenet flags determine the translated conic uniquely and continuously. To see this, use the three point lines as a projective coordinate frame. A conic through the three points has equation
$$
aXY+bXZ+cYZ=0.
$$
The three tangent flags determine the ratios of $a,b,c$, which are nonzero by transversality. Consequently the normalized conics remain in a compact subset of the nonsingular conic space.

Local finiteness leaves only finitely many possibilities for these conics. Correcting the normalizing elements by finitely many representatives gives cocompactness of the action of $\Gamma_C$ on its distinct limit triples. The convergence-group characterization of quasiconvexity now gives finite generation. $\square$

In particular, this proves finite generation whenever $\rho(\Gamma)\subset\mathrm{SL}_3(\mathbb Z)$. Indeed, the invariant symmetric form of a non-elementary principal restriction is unique up to scale and is defined by rational linear equations. Choose a primitive integral representative $J$. All its translates remain primitive integral forms of the same determinant. Within a projectively compact family of nonsingular forms, this bounds their entries, so there are only finitely many.

## 2. A counterexample to finiteness up to conjugacy

The following construction produces an integral Hitchin surface with infinitely many nonconjugate maximal principal restrictions.

### The ambient representation

Consider the Coxeter reflection group of a compact hyperbolic quadrilateral with successive angles
$$
\pi/2,\quad \pi/3,\quad \pi/2,\quad \pi/3.
$$
Use the Cartan matrix
$$
A=
\begin{pmatrix}
2&0&-1&-1\\
0&2&-1&-2\\
-9&-1&2&0\\
-1&-29&0&2
\end{pmatrix}.
$$
It has determinant zero and rank three. The reflections
$$
r_i(v)=v-A_i(v)e_i
$$
on $\mathbb R^4/\ker A$, with $A_i$ denoting row $i$, preserve the quotient integral lattice.

Here is an explicit verification that the resulting surface representation is Hitchin. Replace the four entries of absolute values $1,2,9,29$ at positions $13,24,31,42$ by the negatives of
$$
a=3e^p,\qquad b=ze^q,\qquad
c=3e^{-p},\qquad d=ze^{-q},
$$
where
$$
(p,q)=t\bigl(\log(1/3),\log(2/\sqrt{58})\bigr)
$$
and $z$ is the positive root of
$$
5z^2-6z\cosh(p+q)-27=0.
$$
The determinant is identically zero, and the principal $123$ minor is $-12$. The Coxeter relations persist throughout. At $t=0$ the matrix is the symmetric hyperbolic Gram matrix of the quadrilateral, and at $t=1$ it is $A$.

Restrict to a torsion-free normal finite-index subgroup $\Gamma$ contained in the orientation-preserving subgroup. This path starts at a principal Fuchsian representation, so its endpoint is Hitchin.

The endpoint is Zariski dense. Otherwise the Hitchin Zariski-closure classification in rank three gives an invariant conic for $\Gamma$, necessarily unique and therefore preserved by the entire reflection group. An invariant form would symmetrize $A$. This is impossible since the products of entries around the two orientations of its nonzero four-cycle differ.

### Infinitely many principal subgroups

Let $U=r_1$ and $V=r_2$. They are commuting reflections. In a rational simultaneous eigenbasis they are the coordinate reflections in the first and second coordinates.

For another conjugate reflection
$$
W=I-v\alpha,\qquad \alpha(v)=2,
$$
whose vector and covector have all coordinates nonzero, the three reflections preserve the diagonal form
$$
J(W)=
\operatorname{diag}\left(
\frac{\alpha_1}{v_1},
\frac{\alpha_2}{v_2},
\frac{\alpha_3}{v_3}
\right).
$$
Indeed, $J(W)v=\alpha^t$. This is also their unique invariant form up to scale.

Choose such a conjugate reflection $W_0$, then a regular positive-spectrum element $g\in\Gamma$, and set
$$
W_k=g^k W_0g^{-k}.
$$
We can choose $g$ so that its attracting vector $p$ and the covector $f$ corresponding to its smallest eigenvalue have every coordinate nonzero, the relevant leading coefficients of $g^kv$ and $\alpha g^{-k}$ are nonzero, and
$$
p^tJ(W_0)p\ne0.
$$
These are nonempty Zariski-open conditions on an eigenframe. Conjugating a fixed regular element by the Zariski-dense surface group realizes them.

It follows that
$$
[J(W_k)]\longrightarrow
\left[\operatorname{diag}(f_i/p_i)\right],
$$
a nonsingular projective form.

The forms take infinitely many distinct projective values. Otherwise some fixed diagonal form $J$ would be preserved by infinitely many $W_k$. Each entry of
$$
W_k^tJW_k-J
$$
is an exponential polynomial in $k$ with positive real bases. Infinitely many zeros imply that it vanishes identically, by successively removing its largest exponential term. In particular $J$ is proportional to $J(W_0)$. But the displayed limit form satisfies
$$
p^tJp=0
$$
because $f(p)=0$, contradicting our choice of $g$.

For sufficiently large $k$, the group generated by $U,V,W_k$ is non-elementary. Indeed, the absolute traces of $UW_k$ and $VW_k$ diverge, by the same leading-coefficient computation. Both are then infinite-order elements of the orientation-preserving hyperbolic orbifold group. If they generated an elementary group, they would translate along the same axis, whereas
$$
(UW_k)(VW_k)^{-1}=UV
$$
has order two.

Hence the forms are indefinite, and intersecting these reflection subgroups with $\Gamma$ gives non-elementary principal restrictions.

### Distinguishing maximal subgroups

In the original integral lattice, choose primitive integral representatives $J_k$ of the forms just constructed. Their absolute determinants are unbounded.

Otherwise their projective convergence to a nonsingular form would bound their entries, contradicting the infinitely many projective values.

Absolute determinant is invariant under integral unimodular conjugacy. Passing to a subsequence with distinct absolute determinants therefore gives pairwise nonconjugate conic stabilizers in $\Gamma$. Their orientation-preserving parts are maximal principal subgroups by uniqueness of the invariant conic.

The lemma in Section 1 proves that every one of these maximal subgroups is finitely generated.

**Conclusion.** Finiteness up to conjugacy fails even for an integral, Zariski-dense, closed Hitchin surface on which all maximal principal restriction subgroups are finitely generated.

## 3. The bending construction in dimensions $n\geq5$

Let
$$
m_i=n+1-2i,\qquad M=\operatorname{diag}(m_i),
$$
and put
$$
X=M^4+aM^2-\frac{\operatorname{tr}(M^4+aM^2)}nI,
$$
with the proposed values of $a$. Write
$$
H=5M^3-(3n^2-7)M
$$
and replace $H$ by $-H$ when $n=5$.

Use the pairing
$$
L(\lambda)=\operatorname{tr}(H\operatorname{diag}\lambda).
$$
The elementary power-sum identities give
$$
L(M)=0.
$$
In simple-root coordinates $x_i=\lambda_i-\lambda_{i+1}$, the same functional is
$$
L(x)=\sum_{i=1}^{n-1}
\left(\sum_{j=1}^{i}H_j\right)x_i.
$$

### The angular calculation

Use the orthonormal principal representation basis, and write
$$
RMR^{-1}=cM+sB,\qquad
B_{i,i+1}=B_{i+1,i}=\sqrt{i(n-i)},
$$
where $c=\cos\theta$, $s=\sin\theta$. Let $Y=RXR^{-1}$.

Set $u=c^2,t=s^2$. The proposed quadratic form satisfies the exact identity
$$
Q(\theta)=\sum_{i<j}(H_i-H_j)Y_{ij}^2
=t\left(b_0u^3+b_1u^2t+b_2ut^2+b_3t^3\right).
$$

For $n\geq6$, writing $r=n^2-36$, the coefficient vector is
$$
\frac{n(n^2-1)(n^2-4)(n^2-9)}{1155}
\begin{pmatrix}
7304+208r+72r^2\\
300575+16174r+207r^2\\
320518+25028r+510r^2\\
847+542r+15r^2
\end{pmatrix}.
$$

For $n=5$, with the reversed functional, it is
$$
(405504,-179712,248832,4608).
$$

For reproducibility, the following gives a finite polynomial verification of the calculation. Put $d_i=i(n-i)$. For each $i$, start with $F_0(p)=\delta_{ip}$ and use
$$
F_{\ell+1}(p)
=cm_pF_\ell(p)+sF_\ell(p-1)+sd_pF_\ell(p+1).
$$
Sum, for $1\leq i\leq n$ and $1\leq k\leq4$,
$$
(H_i-H_{i+k})
\prod_{j=i}^{i+k-1}d_j
\left(F_4(i+k)+a(c^2+s^2)F_2(i+k)\right)^2.
$$
The recurrence is diagonal similarity of the tridiagonal matrix above. Extracting coefficients of $c^{6-2j}s^{2+2j}$ gives the displayed expressions. Alternatively, checking $n=6,\ldots,17$ suffices for the general formula, since each coefficient has degree at most eleven by the path expansion and summation over $i$.

For $n\geq6$ all four coefficients are positive. For $n=5$ the first three terms are $u$ times a positive definite binary quadratic form, and the last coefficient is positive.

Consequently
$$
\boxed{Q(\theta)\geq c_n\sin^2\theta}
$$
for some $c_n>0$.

### Uniform control of the errors

Take a separating geodesic with embedded collar of half-width $w$. Bend one side by $\exp(\epsilon X)$. This gives a Hitchin representation by continuity along the bending path.

Consider a closed geodesic of original length $\ell$ with crossings indexed cyclically by $i$. Let $d_i\geq2w$ denote the intervening lengths and $s_i=|\sin\theta_i|$.

In moving principal frames the holonomy product consists of alternating factors
$$
A_i=\exp(d_iM/2),\qquad
B_i=\exp(\sigma_i\epsilon Y_i),
$$
where the signs $\sigma_i$ alternate and $Y_i=R_iXR_i^{-1}$.

Fix an exterior power $k$. Divide each exterior power of $A_i$ by its largest eigenvalue, and split off its first coordinate. The factors then have block form
$$
\begin{pmatrix}1&0\\0&D_i\end{pmatrix}
\begin{pmatrix}a_i&b_i\\c_i&E_i\end{pmatrix},
\qquad
\|D_i\|\leq q=e^{-2w}.
$$
Reversing the product by transpose if needed gives this ordering without changing its spectrum.

Uniformly in the crossing angle,
$$
\|b_i\|+\|c_i\|\leq C|\epsilon|s_i,
\qquad
a_i=1+O(|\epsilon|),\quad E_i=I+O(|\epsilon|).
$$
The essential point is that $Y_i$ is diagonal at both zero and $\pi$.

For small $q$ and $\epsilon$, the cyclic invariant graph is the unique bounded solution of
$$
z_{i+1}
=D_i\frac{c_i+E_iz_i}{a_i+b_iz_i}.
$$
Contraction and the cyclic $\ell^2$ norm give
$$
\|z\|_2\leq Cq|\epsilon|\|s\|_2.
$$
The graph gives the dominant eigenvalue, since the complementary block contracts uniformly. Thus the difference between its logarithm and the sum of the $\log a_i$ is bounded by
$$
Cq\epsilon^2\sum_i s_i^2.
$$

Taylor expansion of the first exterior-power matrix coefficient gives
$$
\log a_i
=\sigma_i\epsilon\sum_{j\leq k}(Y_i)_{jj}
+\frac{\epsilon^2}{2}
\sum_{j\leq k<l}(Y_i)_{jl}^2
+O(|\epsilon|^3s_i^2).
$$
The weighted remainder follows because all nonlinear contributions to the logarithm require departure from and return to the first exterior coordinate. They contain at least two off-diagonal factors.

Combining the exterior powers with weights $H_k-H_{k+1}$ yields
$$
L(\lambda_\epsilon(\gamma))
=\frac{\epsilon^2}{2}\sum_iQ(\theta_i)
+O_n\left((e^{-2w}+|\epsilon|)\epsilon^2
\sum_i s_i^2\right).
$$
The linear term vanishes since the diagonal of $Y_i$ is reversal-symmetric and $H$ is reversal-antisymmetric.

Choose $w$ sufficiently large, then $|\epsilon|>0$ sufficiently small. We obtain
$$
\boxed{
L(\lambda_\epsilon(\gamma))
\geq c'_n\epsilon^2
\sum_i\sin^2\theta_i.
}
$$

This is uniform in the number of crossings and in arbitrarily small crossing angles.

### The exposed face is exactly the principal ray

There is a further useful cancellation. Since $X$ is even in $M$,
$$
\operatorname{diag}(Y_i)-\operatorname{diag}(X)
=O_n(s_i^2).
$$
The alternating signs have zero sum. Applying the preceding exterior-power estimates coordinatewise therefore gives
$$
\left\|\lambda_\epsilon(\gamma)-\frac{\ell}{2}M\right\|
\leq C_n|\epsilon|\sum_i s_i^2.
$$
It follows that
$$
\operatorname{dist}(\lambda_\epsilon(\gamma),\mathbb R_+M)
\leq \frac{C_n'}{|\epsilon|}
L(\lambda_\epsilon(\gamma)).
$$
This inequality extends to positive sums and closure. For the Benoist cone $\mathscr L_\epsilon$ one obtains
$$
\boxed{
\mathscr L_\epsilon\cap\ker L=\mathbb R_+M.
}
$$
In simple-root coordinates this is precisely the ray through $(1,\ldots,1)$.

### Zariski density and entropy

Both side groups are Zariski dense in their respective principal groups. Any proper Hitchin Zariski closure preserves a nondegenerate bilinear form. The first principal group determines that form uniquely up to scale, namely its antidiagonal invariant form $J$.

The second would require
$$
e^{\epsilon X^t}Je^{\epsilon X}\propto J.
$$
Since $X_i=X_{n+1-i}$ and these entries are nonconstant, this is impossible for nonzero $\epsilon$. Thus the bent representation is Zariski dense.

The untouched side contains a convex-cocompact non-elementary Fuchsian subgroup. Its trapped geodesic flow has a positive-entropy ergodic Bowen–Margulis measure, with all periods on the principal ray. Hence the exposed ray carries a positive-entropy ergodic contact.

## 4. Consequences under the draft subgroup theorem

Assume the stated lifting theorem. A positive-entropy ergodic contact on a proper supporting face lifts to a non-elementary subgroup whose whole spectrum lies on that face.

The supporting functional consequently annihilates the linear span of the subgroup cone. Benoist interior in its Zariski closure, together with the Hitchin closure classification and opposition, excludes the full symplectic and odd orthogonal possibilities. Their Cartan space is the opposition-fixed space, which contains an interior point of the ambient cone by averaging an interior point with its opposite.

The remaining possibilities are the principal group and, in dimension seven, split $G_2$. In the seven-dimensional representation the latter has simple-root coordinates
$$
(y,x-y,y,y,x-y,y).
$$
The construction above still exposes only the principal ray in that dimension, so a Zariski-dense $G_2$ restriction cannot carry that particular face.

## 5. What remains unresolved

The rational-normal-curve method gives a precise sufficient condition for finite generation, namely local finiteness of the orbit of the preserved curve in the nonsingular curve space. The integral rank-three argument establishes that condition.

For general real Hitchin representations, I do not have a proof of this local finiteness. Compactness of normalized Frenet triples alone is insufficient. A sequence of distinct translated rational normal curves could converge to a nonsingular one while the normalized subgroup limit sets degenerate to three points. The usual infinitesimal rigidity argument using many Frenet contacts does not address that degeneration.

Thus my conclusions are:

| Assertion | Result |
|---|---|
| Finiteness up to conjugacy of maximal principal restrictions | **False**, already for $n=3$ |
| Finite generation for integral rank-three Hitchin surfaces | **Proved** |
| Finite generation for arbitrary real Hitchin surfaces | **Unresolved here** |
| Proposed quadratic angular inequality for every $n\geq5$ | **Proved** |
| Uniform bending estimate and exposed principal ray | **Proved** |
| Positive-entropy contact on that ray in Zariski-dense examples | **Proved** |

The counterexample also means that general finite generation, even if established, would not suffice to deduce finiteness up to conjugacy.
