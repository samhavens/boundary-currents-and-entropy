# How smooth can the boundary map between two hyperbolic surfaces be?

> **Unreviewed working paper.** This is an AI-generated mathematical proposal. The conclusions below are the draft’s claims. They have not been independently established. See the [research index](README.md) for scope and open questions.

> **Two hyperbolic metrics on the same closed surface determine a homeomorphism of the circle at infinity. How large a set can that homeomorphism agree with a smooth diffeomorphism on?**

There is a classical rigidity theorem saying that the boundary homeomorphism is either Möbius or singular. But singularity leaves enormous room for complicated behavior on exceptional sets of Lebesgue measure zero. Such sets can have Hausdorff dimension arbitrarily close to one.

I get a candidate for an exact answer, involving the geometry of common covers of the two surfaces. I also get some rather surprising consequences, including a distinction between genericity in the sense of measure and genericity in the sense of category.

The main new argument is a rigidity principle for fractal probability distributions in three-dimensional projective geometry. It uses four different systems of coordinates, entropy at small scales, and a characterization of measures which are locally products in several incompatible coordinate systems.

I will give the full research argument. I regard the small-scale entropy rigidity argument in Sections 6–8 as the part most deserving of independent scrutiny. I have not checked the literature for priority, and I would not yet present this as a refereed theorem.

---

# 1. The question

Let $X,Y$ be two marked hyperbolic metrics on a closed oriented surface $S$ of genus at least two.

Write
$$
\Gamma=\pi_1(S)
$$
and let
$$
\rho_X,\rho_Y:\Gamma\longrightarrow\mathrm{PSL}_2(\mathbb R)
$$
be their holonomies.

There is a unique orientation-preserving boundary homeomorphism
$$
h:S^1\longrightarrow S^1
$$
satisfying
$$
h\rho_X(\gamma)=\rho_Y(\gamma)h
\qquad(\gamma\in\Gamma).
$$

This homeomorphism is quasisymmetric.

If $X\ne Y$ as marked metrics, classical boundary rigidity implies that $h$ is singular. In particular,
$$
h'(x)=0
$$
at Lebesgue-almost every point, in smooth local coordinates.

Here are some increasingly strong questions.

* Can $h$ agree with a Möbius transformation on an uncountable set?
* Can that set have positive Hausdorff dimension?
* Does allowing an arbitrary $C^1$ diffeomorphism instead of a Möbius transformation increase the largest possible dimension?
* Is there a geometric explanation for every positive-dimensional exceptional set?
* For a generic pair of hyperbolic surfaces, can a smooth curve have a positive-dimensional intersection with the graph of $h$, away from horizontal and vertical tangencies?

The answer I obtain to the third question is particularly interesting.

**Allowing arbitrary $C^1$ diffeomorphisms appears to give no increase whatsoever in the maximal dimension.**

---

# 2. A proposed exact dimension theorem

For $M\in\mathrm{PSL}_2(\mathbb R)$, define
$$
K_M=\{\gamma\in\Gamma:
\rho_Y(\gamma)=M\rho_X(\gamma)M^{-1}\}.
$$

This is the subgroup on which the two holonomies agree after conjugation by $M$.

Let $\delta_X(K)$ denote the critical exponent of a subgroup $K$, measured in the $X$-metric:
$$
\delta_X(K)=
\limsup_{R\to\infty}
\frac1R
\log\#\{\gamma\in K:d(o,\rho_X(\gamma)o)\le R\}.
$$

For elementary groups we use exponent zero.

Define the **common exponent**
$$
D(X,Y)=\sup_{M\in\mathrm{PSL}_2(\mathbb R)}\delta_X(K_M).
\tag{1}
$$

This number has an immediate geometric interpretation. For a convex-cocompact subgroup, its critical exponent is the Hausdorff dimension of its limit set. On the limit set of $K_M$, the boundary map $h$ agrees exactly with $M$.

Thus common geometric pieces automatically give smooth coincidence sets.

My proposed theorem is the converse, including a sharp quantitative assertion.

## Theorem 1 — Smooth coincidence rigidity

For two marked closed hyperbolic surfaces,
$$
\boxed{
\begin{aligned}
D(X,Y)
&=\sup_{M\in\mathrm{PSL}_2(\mathbb R)}
\dim_H\{x:h(x)=M(x)\}\\
&=\sup_{\varphi\in\mathrm{Diff}^1_+(S^1)}
\dim_H\{x:h(x)=\varphi(x)\}\\
&=\sup_{\varphi\in\mathrm{Diff}^1_+(S^1)}
\overline{\dim}_{\mathrm B}\{x:h(x)=\varphi(x)\}.
\end{aligned}}
\tag{2}
$$

The estimates hold for local diffeomorphisms on compact subintervals as well.

Here $\overline{\dim}_{\mathrm B}$ is upper box dimension. It captures the number of separated points observable at individual small scales and can be strictly larger than Hausdorff dimension.

If $D(X,Y)>0$, the supremum in (1) is attained by a nonelementary common-holonomy subgroup.

In particular, the following are equivalent.

1. The boundary map agrees with a $C^1$ diffeomorphism on a set of positive Hausdorff dimension.
2. It agrees with a Möbius transformation on a set of positive Hausdorff dimension.
3. The two marked holonomies agree, after conjugation, on a nonelementary subgroup.
4. They agree on a free rank-two subgroup.
5. Some finite cover of $S$ contains a compact subsurface of negative Euler characteristic on which the lifted metrics are marked-isometric.

The equivalence with the last statement uses Scott's subgroup separability theorem.

There are three points worth emphasizing.

First, the smooth map in the hypothesis does not have to be analytic.

Second, the subgroup in the conclusion is allowed to depend on the exceptional set. I do not prove that an arbitrary individual Möbius map with a positive-dimensional coincidence set must itself have a nonelementary stabilizer.

Third, the conclusion about generic surfaces is unusually strong.

## Corollary 1 — Generic smooth intersections have dimension zero

For a residual set of pairs $(X,Y)$ of marked hyperbolic metrics, which also has full Lebesgue measure in the product of Teichmüller spaces,
$$
\boxed{
\overline{\dim}_{\mathrm B}
\{x:h(x)=\varphi(x)\}=0
\quad\text{for every }C^1\text{ diffeomorphism }\varphi.
}
\tag{3}
$$

The universal quantifier over all smooth diffeomorphisms is important.

To see why the genericity assertion follows, observe that any nonelementary common subgroup contains a nonidentity element $\gamma$ with
$$
\ell_X(\gamma)=\ell_Y(\gamma).
$$
For each fixed $\gamma\ne1$, this is a proper real-analytic equation in Teichmüller space. There are countably many such equations.

In fact the argument shows that a generic pair has no nontrivial marked length coincidence at all.

---

# 3. Why the problem is difficult

Suppose $h=M$ on a set $E$ of positive Hausdorff dimension.

Zooming in on the boundary using deck transformations gives new coincidence sets with new Möbius maps:
$$
E\longmapsto \rho_X(\gamma)^{-1}E,\qquad
M\longmapsto
\rho_Y(\gamma)^{-1}M\rho_X(\gamma).
\tag{4}
$$

If these maps took only countably many values in a suitable invariant statistical limit, there would be a stabilizer subgroup, and the problem would be essentially finished.

The obstacle is that the limiting maps might have a genuinely fractal distribution in the three-dimensional group $\mathrm{PSL}_2(\mathbb R)$.

In the previous length-cone problem, there was an argument yielding zero information dimension of certain projective identifications. That made atomicity considerably easier.

Here we have no such preliminary estimate.

Indeed, a particularly troublesome possibility is that the space of projective identifications carries a measure of dimension, say, $1.2$, with $0.4$-dimensional conditional measures along each of a continuum of geometric directions.

The following argument rules out this kind of distribution by exploiting a feature peculiar to projective transformations of the circle.

**The projective transformations that agree at a point to first order form a straight line in projective matrix space.**

Moreover, the directions of these lines, as the contact point varies, form a nondegenerate conic in the projectivized tangent space.

That is where the geometry enters.

---

# 4. A dynamical model of the coincidence sets

For clarity, I use logarithms to base two in the entropy calculations. Hyperbolic translation lengths and critical exponents retain their usual natural-logarithm normalization.

Take a finite Markov coding $(\Sigma,T)$ of the $X$-geodesic flow, with positive Hölder roof. After recoding, write $a(x)\in\Gamma$ for the locally constant transition.

Let $f(x)$ and $p(x)$ be the forward and backward endpoints in the lifted $X$-rectangles.

We have
$$
f(Tx)=\rho_X(a(x))^{-1}f(x)
$$
and the identical equivariance for $p$. The corresponding $Y$-endpoints are $h(f)$ and $h(p)$.

The future $F=(x_0,x_1,\ldots)$ determines $f$, and the past $P=(\ldots,x_{-2},x_{-1})$, with the current rectangle included when necessary, determines $p$.

Consider the skew product
$$
\widehat T(x,M)=
\left(
Tx,\ \rho_Y(a(x))^{-1}M\rho_X(a(x))
\right).
\tag{5}
$$

Compactify the matrix variable in
$$
\mathbb P(\mathrm{Mat}_{2\times2}(\mathbb R))
\simeq\mathbb{RP}^3.
$$
Every transformation in (5) extends to an invertible projective transformation of this compact space.

The incidence condition
$$
M f(x)=h(f(x))
\tag{6}
$$
can be written in homogeneous coordinates as
$$
Mv(f(x))\wedge v(h(f(x)))=0.
$$
This is closed, even when $M$ is singular.

Let $\widehat\mu$ be an invariant ergodic measure for this incidence skew product. Write $\mu$ for its symbolic marginal, and $\nu$ for its matrix marginal.

Put
$$
h_0=h_\mu(T),
$$
and define the two conditional entropy rates
$$
s_+=H(x_0\mid P,M),\qquad
s_-=H(x_{-1}\mid F,M).
\tag{7}
$$

More intrinsically,
$$
s_+=\lim_{n\to\infty}\frac1n H(F^n\mid M),
\qquad
s_-=\lim_{n\to\infty}\frac1n H(P^n\mid M).
\tag{8}
$$

The identities follow from the chain rule, stationarity and the invertibility of the matrix update along a known word.

One must **not** simply assert $s_+=s_-$. For an arbitrary stationary invertible skew product, one of these conditional entropy rates can be larger than the other.

We will prove equality in this setting.

## 4.1. Singular matrices cannot carry positive forward conditional entropy

If the matrix $M$ has rank one, condition (6) implies either
$$
f=\ker M
$$
or
$$
h(f)=\operatorname{im}M.
$$

There are at most two possible forward endpoints given $M$. The one-sided coding has bounded multiplicity on a fixed rectangle, so
$$
s_+=0.
\tag{9}
$$

Thus every ergodic component with $s_+>0$ is supported on nonsingular projective matrices.

## 4.2. An invariant nonsingular matrix maps both endpoints

Suppose $s_+>0$ and hence $M$ is nonsingular.

Then
$$
Mp=h(p)
\quad\text{almost surely}.
\tag{10}
$$

To prove this, take a recurrent point $(x,M)$ of the skew product and a forward-return sequence $n_j\to\infty$.

Write
$$
g_n=a(x)a(Tx)\cdots a(T^{n-1}x).
$$

The matrices
$$
\rho_X(g_{n_j})^{-1},\qquad
\rho_Y(g_{n_j})^{-1}
$$
act projectively by collapsing compact sets away from the relevant exceptional endpoint to the respective past endpoints of the returned trajectory.

Choose $z$ away from the forward exceptional endpoint, with $Mz$ away from the corresponding target exceptional endpoint. Then
$$
M(T^{n_j}x)\rho_X(g_{n_j})^{-1}z
=\rho_Y(g_{n_j})^{-1}Mz.
$$
Taking the recurrent limit proves (10).

## 4.3. The two stretches must agree

Let
$$
\chi_X=\frac{1}{\log 2}\int r_X\,d\mu,\qquad
\chi_Y=\frac{1}{\log 2}\int r_Y\,d\mu
$$
be the mean logarithmic expansion rates of the corresponding endpoint cocycles, in bits per symbolic step.

The matrices map the two endpoints to the two corresponding endpoints. Along a return to a bounded region of the matrix space, the diagonal expansions of the two cocycles therefore have the same linear growth rate.

Equivalently, take coordinates sending the two actual endpoints to $0,\infty$. The matrix there is multiplication by a positive scalar, and its logarithm changes by the difference of the two endpoint expansion cocycles. Stationarity makes this difference have zero mean.

Thus
$$
\chi_X=\chi_Y=\chi.
\tag{11}
$$
By the entropy bound for the curvature $-1$ geodesic flow,
$$
h_0\leq\chi.
\tag{12}
$$

---

# 5. The geometry of conditional matrix distributions

We now prove two facts.

1. Conditioning on an entire future puts the matrix distribution on a projective line.
2. The entropy dimension along that line is explicitly determined by the conditional entropy missing in the opposite direction.

## 5.1. The derivative at the endpoint is determined by the future

Define
$$
D(x,M)=\log |M'(f(x))|
$$
using smooth angular coordinates.

From (5),
$$
D\circ\widehat T=D+\psi(F),
\tag{13}
$$
where $\psi$ depends only on the future. This follows from the derivative chain rule and (6).

I claim that $D$ itself is future measurable.

A convenient general lemma is the following.

**Lemma.** Suppose an ergodic invertible extension has a real measurable observable $D$ satisfying (13), where the increment is measurable from the future of the base shift. Then $D$ is measurable from that future.

For the proof, let $\kappa_F$ be the conditional law of $D$ given $F$. The law at $TF$ is a mixture of translations of the laws at the possible preceding futures.

Take a fixed Gaussian density $G$ and the strictly convex functional on probability measures
$$
J(\kappa)=\|G*\kappa\|_2^2.
$$
It is translation invariant and strictly convex because Gaussian convolution is injective.

Jensen's inequality and stationarity force equality in the mixture almost surely. Thus
$$
\kappa_{TF}=\tau_{\psi(F)}\kappa_F
$$
on the actual branch.

Choose the lower median $m(F)$ of $\kappa_F$. Then
$$
m(TF)=m(F)+\psi(F).
$$
Consequently $D-m(F)$ is invariant, so ergodicity makes it constant. This proves the lemma.

Applying it to both directions shows that
$$
\log|M'(f)|\text{ is future measurable},
\qquad
\log|M'(p)|\text{ is past measurable}.
\tag{14}
$$

Since the value and derivative at $f$, together with the value at $p$, determine a Möbius transformation uniquely, the matrix $M$ is itself measurable from the full bilateral symbolic sequence.

This last fact will matter when passing to microscopic conditional distributions.

## 5.2. The conditional supports are straight lines

Fix $F$. Rotate the source and target projective coordinates so that
$$
f=\infty,\qquad h(f)=\infty.
$$

The possible matrices have the form
$$
z\longmapsto a(F)z+b,
\tag{15}
$$
where $a(F)>0$ is fixed by (14).

In projective matrix coordinates these maps form a straight line:
$$
\left[
\begin{pmatrix}
a(F)&b\\0&1
\end{pmatrix}
\right].
$$

Write
$$
\lambda_F=\mathcal L(M\mid F).
$$
We have shown that $\lambda_F$ is supported on this line.

At a matrix $M$, trivialize the tangent space through right multiplication. The direction of the line is the nilpotent vector field with a double zero at the contact point $f$.

In an affine coordinate $z$, the field is proportional to
$$
(z-f)^2\frac{\partial}{\partial z}.
\tag{16}
$$

As $f$ varies, its projective coordinates are
$$
[1:-2f:f^2].
$$
These lie on a nondegenerate conic.

**Any three different such directions are linearly independent.**

This is just the Vandermonde determinant.

The same description holds for the past-conditional laws.

---

## 5.3. Conditional entropy dimensions

Let $Q_j$ denote a regular dyadic partition of projective matrix space at scale $2^{-j}$. Use a fixed finite partition into bounded projective affine charts to handle coordinates.

I claim
$$
\lim_{j\to\infty}\frac1j H(Q_j(M)\mid F)
=\frac{h_0-s_-}{\chi},
\tag{17}
$$
and, symmetrically,
$$
\lim_{j\to\infty}\frac1j H(Q_j(M)\mid P)
=\frac{h_0-s_+}{\chi}.
\tag{18}
$$

Here is a proof which also records the scaling property we will need later.

In the line coordinates (15), extending the future one step backwards acts on the translation parameter by an affine map
$$
b\longmapsto A b+B,
\tag{19}
$$
where $A>0$ and both coefficients are determined by the extended future. The mean of $\log_2 A$ is $\chi$. Products of the $A$'s have exponential growth, by the hyperbolic coding estimates.

Conditioning on $F$ and a past word of length $n$, the remaining law of the initial matrix is therefore an affine contraction of the conditional law at the shifted future, of ratio
$$
2^{-n\chi+o(n)}
$$
at almost every sample.

Moreover the chain rule gives the exact identity
$$
I(P^n;M\mid F)=n(h_0-s_-).
\tag{20}
$$

To obtain the upper bound in (17), choose
$$
n=\left\lceil(1+\varepsilon)j/\chi\right\rceil.
$$
Given $F,P^n$, the matrix can be estimated to scale $2^{-j}$ with probability tending to one. Indeed, restrict the terminal translation to a compact range, use (19), and finally let the compact range grow. Since the ambient partition has $O(2^{3j})$ cells, the residual entropy is $o(j)$.

Thus
$$
H(Q_j(M)\mid F)\le n(h_0-s_-)+o(j).
$$

For the lower bound, take
$$
n=\left\lfloor(1-\varepsilon)j/\chi\right\rfloor.
$$

Given $F$, the translation coordinate of the initial $M$ is determined to accuracy $O(2^{-j})$ on compact charts by its $Q_j$-cell. Given also the first $k$ reverse symbols, this determines the translated matrix at reverse time $k$ to accuracy tending to zero, uniformly for $0\le k\le n$ outside a set of probability tending to zero.

It follows that
$$
H(P^n\mid F,Q_j(M))\le n s_-+o(n).
\tag{21}
$$

For a precise justification of this last inference, approximate the conditional probabilities of the next reverse symbol given $(F,M)$ in mean by continuous probability vectors bounded away from zero. Such approximations have expected logarithmic loss arbitrarily close to $s_-$. Use the reconstructed matrix and the already known extended future as input to these probability vectors at each of the $n$ steps. The errors in their expected logarithmic losses tend to zero by boundedness, stationarity and the reconstruction estimate. The entropy is bounded above by the expected loss of this predictor.

Subtract (21) from $H(P^n\mid F)=nh_0$. This gives the lower bound in (17). Let $\varepsilon\downarrow0$.

The reversed argument proves (18).

---

# 6. A three-sample upper bound and a three-direction lower bound

These are two complementary ways to estimate how much information the matrix can contain.

Assume $s_+>0$.

The conditional forward endpoint distribution given $M$ is nonatomic. This follows from the conditional Shannon–McMillan theorem, or directly by applying the information chain rule to the future given the past and $M$. An atom of the future law would be inconsistent with the positive conditional information rate. The finite multiplicity of the endpoint coding passes nonatomicity to the endpoint.

Define
$$
e_+=\frac{h_0-s_+}{\chi},\qquad
e_-=\frac{h_0-s_-}{\chi}.
\tag{22}
$$

### 6.1. Three independent future samples determine the matrix

Sample three full symbolic sequences independently conditional on $M$, retaining their futures $F_1,F_2,F_3$.

The three corresponding pairs
$$
(f_i,h(f_i)),\qquad i=1,2,3,
$$
determine $M$ almost surely.

Entropy subadditivity and conditional independence imply
$$
I(M;F_1^n,F_2^n,F_3^n)
\le 3 I(M;F^n)
=3n(h_0-s_+)+o(n).
\tag{23}
$$

The forward words estimate both the source and target endpoints to accuracy $2^{-n\chi+o(n)}$, by (11). Projective interpolation is smooth away from coinciding triples.

Restrict to triples separated by a fixed small amount, use (23), and then let the exceptional probability tend to zero.

We get
$$
\limsup_{j\to\infty}\frac1j H(Q_j(M))
\le 3e_+.
\tag{24}
$$

This part has a very tangible interpretation. Three observations suffice to identify a projective transformation, and each observation conveys at most $e_+$ units of dimension about it.

### 6.2. Three transverse conditional lines require at least $3e_-$

The matching lower bound is
$$
\liminf_{j\to\infty}\frac1j H(Q_j(M))
\ge 3e_-.
\tag{25}
$$

The proof is important because its equality case contains the main rigidity.

Sample four independent full sequences conditional on $M$. Write $f_1,\ldots,f_4$ for their forward endpoints. In a bounded projective affine matrix chart write $X\in\mathbb R^3$ for the coordinates of $M$, and $v_i$ for the line direction associated to $f_i$.

Almost surely every three of $v_1,\ldots,v_4$ are independent.

Choose one triple, for instance the first three. Partition the chart and the triple of directions into finitely many sufficiently fine bins $B$. Outside a small exceptional probability, the three directions have determinant bounded away from zero. In each good bin choose a linear coordinate system $A_B$ sending the three approximate directions to the three coordinate axes.

Let $U$ be an independent uniform translation of the dyadic grid in these coordinates. Use the nested grids
$$
Q_n^{B,U}(X)=
\left\lfloor 2^n(A_BX-U)\right\rfloor.
$$

Choose a scale $n$ uniformly from $1,\ldots,N$, and consider the next $k$ dyadic digits of all three coordinates. Write these three words as $Z_1,Z_2,Z_3$. Let $\mathcal D$ record $n,B,U$ and the parent cell at depth $n$.

For fixed bins and $k$, entropy telescoping gives
$$
\lim_{N\to\infty}
H(Z_1,Z_2,Z_3\mid\mathcal D,F_i)
=k e_-
\qquad(i=1,2,3).
\tag{26}
$$

Here one uses (17). The finite bins and the bounded changes of linear coordinates contribute only bounded terms to the entropies at the ends of the telescoping sum.

Given the exact future $F_i$, the possible $X$'s lie on a straight line almost parallel to coordinate $i$. Inside the parent cell, the other two coordinates vary by at most $C\varepsilon2^{-n}$ if the direction bins have width $\varepsilon$.

The uniformly translated grid ensures that with probability at least $1-C'2^k\varepsilon$ those other two $k$-digit words are determined.

Thus, first taking $N\to\infty$ and then refining the direction bins and removing the exceptional triples,
$$
H(Z_{-i}\mid\mathcal D,F_i)=o(1),
\tag{27}
$$
where $Z_{-i}$ means the other two coordinates.

It follows that
$$
\begin{aligned}
H(Z_i\mid\mathcal D,Z_{-i})
&\ge H(Z_i\mid\mathcal D,Z_{-i},F_i)\\
&=k e_--o(1).
\end{aligned}
$$

Finally,
$$
H(Z_1,Z_2,Z_3\mid\mathcal D)
\ge\sum_{i=1}^3 H(Z_i\mid\mathcal D,Z_{-i}).
\tag{28}
$$
This is an elementary entropy inequality following from the chain rule.

Telescoping the left side and using the equivalence of fixed regular grids proves (25).

Combining (24) and (25) gives
$$
e_-\le e_+,\qquad s_-\ge s_+>0.
$$
In particular the past endpoint conditioned on $M$ is also nonatomic.

Reverse time and repeat the argument. This gives the reverse inequality.

We have proved
$$
\boxed{
s_+=s_-=:s,\qquad
e_+=e_-=:e,\qquad
\lim_{j\to\infty}\frac1jH(Q_j(M))=3e.
}
\tag{29}
$$

Moreover
$$
0\le e=\frac{h_0-s}{\chi}<1.
\tag{30}
$$

We must rule out $0<e<1$.

This is the central issue.

---

# 7. A fractal product rigidity argument

The estimates above have saturated. The upper bound from three observations agrees exactly with the lower bound from three independent directions.

Equality of these entropy bounds has a strong consequence. Under sufficiently small magnification, the matrix law must become a product measure in essentially every coordinate system formed from three conditional contact directions.

A probability measure cannot behave like that in several incompatible coordinate systems unless it is locally absolutely continuous or has atomic degeneracies.

## 7.1. Equality forces independent coordinates in tangent distributions

Return to the randomly translated grids of Section 6, now using all four triples of the four directions.

Keep the same finite bin $B$ for all four grids. It contains the chart and the approximated directions of all four endpoints. Give the grids independent translations.

Fix a triple. From (26)–(29), for each fixed $k$, the entropy deficit
$$
H(Z\mid\mathcal D)
-\sum_{i=1}^3 H(Z_i\mid\mathcal D,Z_{-i})
$$
tends to zero in the successive limits.

This deficit controls the total correlation. For three variables, the chain rule and submodularity give
$$
\sum_i H(Z_i\mid\mathcal D)-H(Z\mid\mathcal D)
\le
2\left(
H(Z\mid\mathcal D)
-\sum_i H(Z_i\mid\mathcal D,Z_{-i})
\right).
\tag{31}
$$

The expression on the left is the mean relative entropy of the joint digit distribution from the product of its three marginals.

By Pinsker's inequality, the joint distribution of the next $k$ digits inside the rescaled parent cell approaches a product distribution in mean total variation.

Take a diagonal sequence of scales and bins with the following order.

1. Fix the finite bins and the desired number of digits.
2. Let the range of averaged starting scales tend to infinity.
3. Refine the bins and increase the number of digits under consideration.
4. Allow the determinant cutoff to tend to zero sufficiently slowly.

Extract a joint weak limit of the four normalized cell measures, their bases and the marked sample positions.

For each of the four limiting measures, the finite dyadic digit distributions are products at all depths. Hence the limiting measure itself is a product of three one-dimensional distributions in its own basis.

The marked positions are interior almost surely. To see the relevant boundary assertion, for a randomly translated grid the position of the original sample inside its parent cube is uniform on the unit cube. Also, conditional on the normalized parent measure, the marked sample has that measure as its distribution. Both facts pass to the limiting distributions. In particular the dyadic boundaries have zero mass almost surely.

We obtain four local product descriptions.

There are two technical issues left before comparing them.

* The limiting one-dimensional distributions must be nonatomic.
* The four coordinate descriptions must describe restrictions of the same local measure.

I give the details because a failure at either point would invalidate this approach.

---

## 7.2. Conditional nonatomicity survives magnification

Assume $e>0$.

First the law $\lambda_F$ on an individual affine line is nonatomic almost surely.

Indeed, under a reverse-symbol extension, the future-conditional law is restricted to a branch and then transported by the invertible affine map (19). A point atom maps to an atom of the corresponding shifted conditional law, almost surely. The event of being sampled from an atom is therefore invariant up to a null set, by stationarity. Ergodicity gives the dichotomy between atomic and nonatomic conditionals.

If the conditionals were purely atomic, their normalized quantization entropy would converge to zero. This follows by truncating each conditional discrete distribution to a finite collection of atoms and using bounded ambient dimension on the remainder. It contradicts (17) and $e>0$.

The more delicate issue is that nonatomic measures can have atomic tangent distributions. We need to use stationarity to exclude that possibility here.

In the affine line coordinate $b$, let $A_m$ be the accumulated expansion of (19) over a reverse word of length $m$. For each scale $n$, stop at the first $m$ for which
$$
A_m\ge 2^n.
$$
Every one-step factor is bounded above, so the overshoot is bounded:
$$
2^n\le A_m\le C2^n.
\tag{32}
$$

The stopping word is determined by the given future and the selected reverse prefix. Conditional on that information, the original line distribution is exactly the image of the line distribution at the stopped future under an affine contraction of scale comparable to $2^{-n}$.

A useful fact is that the stopped future laws, when $n$ is averaged uniformly over $1,\ldots,N$, are dominated by a fixed multiple of the stationary future law.

Indeed, each reverse time can be the first passage for only boundedly many integer levels, by the overshoot bound. Uniform hyperbolicity of the coding gives stopping times at most $CN+C$. Summing expectations and using stationarity proves the assertion. Positive mean expansion and an almost-sure truncation also suffice here.

Consequently, the stopped conditional line measures remain uniformly nonatomic in probability. In an affine line coordinate this means
$$
\lim_{\eta\downarrow0}\limsup_{N\to\infty}
\mathbb E\left[
\sup_t\lambda_{F_{\rm stop}}([t-\eta,t+\eta])
\right]=0.
\tag{33}
$$

For this estimate first restrict the scalar and slope coordinates to compact sets of arbitrarily high probability. On a fixed compact set, nonatomicity implies convergence of the concentration function to zero, and the domination gives the desired mean convergence. Remove the compact restriction at the end.

Here is how (33) controls the normalized grid measures.

Take a fixed reference dyadic chart grid at scale $2^{-n}$. A stopped copy of the line law, restricted to a fixed compact terminal scalar range, meets only boundedly many reference parent cells. Within one of these cells a ball of normalized radius $\eta$ pulls back, under the stopped affine expansion, to an interval of radius $O(\eta)$.

The expected maximal mass of such a ball under the conditional parent measure is consequently bounded by a fixed multiple of the right hand concentration function in (33), plus the discarded tail. The reason is that the parent mass cancels when averaging the normalized restriction over the possible parent cells.

There is a small measurability precaution concerning the finite direction bins. For any fixed bin partition,
$$
I(X;B\mid F_i,Q_n^{\rm ref}(X))\longrightarrow0.
\tag{34}
$$
This follows from martingale convergence of the conditional probabilities of the finite variable $B$ as the reference cells shrink. Thus conditioning on $B$ changes the conditional parent laws by a quantity tending to zero in mean total variation. This removes the bins before the concentration bound is summed. In particular, one does not incur an erroneous factor equal to the number of direction bins.

On bases restricted to a fixed condition-number bound, the reference cells and the adapted cells meet only boundedly many of one another. Along the $i$-th conditional line, a normalized coordinate interval of length $\eta$ pulls back to a ball of diameter $O(\eta2^{-n})$. The preceding argument applies to that coordinate.

Finally, a mixture of probability distributions has concentration function bounded above by the average of their concentration functions.

It follows that each limiting coordinate marginal for every good triple is nonatomic. Letting the fixed bound on the condition numbers tend to infinity proves the assertion almost surely.

This is exactly the step that would fail for arbitrary nonstationary fractal measures whose mass oscillates between full and zero dimensional behavior over very long blocks of scales.

---

## 7.3. The four product distributions describe the same local measure

For each of the four bases, express the normalized restriction in common spatial coordinates centered at the actual marked point:
$$
w=2^n(X'-X).
$$

Before taking limits, each of the four measures in these coordinates is a normalized restriction of the same law
$$
\mathcal L(X\mid B)
$$
to its respective translated parallelepiped.

The limiting parallelepipeds all contain the origin in their interiors almost surely. The origin lies in the support of each limiting measure by the marked-sample property.

On a common open neighborhood of the origin the limiting measures are proportional.

One clean way of verifying this is to take two continuous test functions $u,v$ compactly supported in the limiting common neighborhood. Approximate along a joint convergent realization of the grids and measures. For sufficiently late stages the two tests lie in both relevant cells, and
$$
\left(\int u\,d\eta_1\right)
\left(\int v\,d\eta_2\right)
=
\left(\int u\,d\eta_2\right)
\left(\int v\,d\eta_1\right).
\tag{35}
$$
This identity holds because the two restrictions before normalization come from the same underlying measure.

Pass to the limit, choosing a nonnegative $v$ with positive integral in the common neighborhood.

This proves proportionality without needing any uniform bound on the ratios of the masses of the different cells.

We have arrived at a local measure on $\mathbb R^3$ which is a product in four bases formed by choosing three of four directions in general position. All of its coordinate marginals are nonatomic.

---

# 8. A local product in incompatible bases must have a density

This last part is elementary and, I think, quite beautiful.

### Lemma 4 — Local product shear rigidity

Let a locally finite nonzero measure in $\mathbb R^3$ be locally a product of nonatomic measures in each of the coordinate systems determined by triples from four vectors $v_1,\dots,v_4$, every three of which are linearly independent.

Then the measure is locally absolutely continuous near the marked support point.

### Proof

Use the first three vectors as the standard coordinate vectors. The fourth vector has all three coordinates nonzero, so after rescaling it we can write
$$
v_4=(a,b,1),\qquad ab\ne0.
$$

In a common small neighborhood the measure has the two product descriptions
$$
dA(x)\,dB(y)\,dC(z)
\tag{36}
$$
and
$$
dD(x-az)\,dE(y-bz)\,dF(z).
\tag{37}
$$

The notation in (37) means the pushforward of a product measure by the indicated linear change of coordinates.

Restrict to a small ordinary rectangular box contained in the neighborhood.

Disintegrate over $z$. Equations (36) and (37) imply that, for almost every admissible $z$, the restriction of $A$ to an interior interval is proportional to a translate of $D$ by $az$.

Since $C$ is nonatomic, there are distinct such $z_j\to z_0$. Comparing the two formulas at $z_j$ and $z_0$ gives
$$
\tau_{t_j}A=c_j A
\tag{38}
$$
on a smaller interior interval, where
$$
t_j=a(z_j-z_0)\ne0,\qquad t_j\to0.
$$

Choose one smooth compactly supported test function $\psi$ on that interval with positive integral against $A$. Testing (38) against $\psi$ and dividing by $t_j$ shows that the scalars
$$
\frac{c_j-1}{t_j}
$$
have a finite limit, say $c$.

Testing against every smooth compactly supported function then gives the distributional differential equation
$$
A'=cA
$$
up to the sign convention for translations.

The only locally finite measure solutions are multiples of an exponential density with respect to Lebesgue measure. Indeed, multiplying by the appropriate exponential gives a distribution with derivative zero.

Thus $A$ is locally absolutely continuous.

The same argument gives local absolute continuity of $B$. Using the alternative basis in which $v_4$ replaces the first or second vector gives the assertion for $C$.

The product measure is locally absolutely continuous. ∎

### Applying the lemma

The four limiting descriptions in Section 7 satisfy precisely the hypotheses of Lemma 4.

Therefore a typical normalized cube measure is locally absolutely continuous at its sampled point.

The marked point has the normalized cube measure as its conditional distribution. It follows by disintegration that almost every such cube measure is absolutely continuous almost everywhere with respect to itself, which is equivalent to being absolutely continuous with respect to Lebesgue measure.

For an absolutely continuous probability on a three-dimensional unit cube, the normalized entropy of its first $k$ dyadic digits tends to three:
$$
\lim_{k\to\infty}\frac1k H_k(\eta)=3.
$$

This holds without assuming a finite differential entropy, by truncating the density on sets of arbitrarily large probability.

But the telescoping calculation that produced the tangent distributions gives
$$
\mathbb E H_k(\eta)=3ek
\quad\text{for every fixed }k.
\tag{39}
$$

Since $H_k(\eta)\le3k$, dominated convergence implies
$$
3e=3.
$$

This contradicts $e<1$ from (30).

We have proved
$$
\boxed{e=0,\qquad
s_+=s_-=h_0,\qquad
H(Q_j(M))=o(j).}
\tag{40}
$$

This is the main entropy rigidity conclusion.

The initially conceivable fractal distribution of projective transformations has been forced to have zero information dimension.

---

# 9. Zero information dimension forces an atomic law

At this point we can use a considerably simpler infinitesimal argument.

I include it because it is an appealing general device for rigidity questions involving very thin invariant sets.

Suppose $\nu$, the distribution of $M$, is nonatomic.

Use balls in a fixed smooth metric on the compact projective matrix space. Define
$$
b_n=\int-\log_2\nu(B(m,2^{-n}))\,d\nu(m).
$$
Equation (40) gives
$$
b_n=o(n).
$$

For every fixed integer $k$,
$$
\frac1N\sum_{n=k+1}^N(b_{n+k}-b_{n-k})\longrightarrow0.
$$
Consequently there is a sequence $r_j\downarrow0$ such that
$$
\int\log
\frac{\nu(B(m,Cr_j))}
     {\nu(B(m,r_j/C))}
\,d\nu(m)\longrightarrow0
\tag{41}
$$
for every fixed $C>1$.

In words, at these scales a bounded multiplicative change in radius loses negligible probability mass on average.

For different nonsingular projective matrices define the direction
$$
\mathcal D(m,n)=
\left[
m^{-1}n-\frac{\operatorname{tr}(m^{-1}n)}2I
\right]\in\mathbb P(\mathfrak{sl}_2).
$$

This is well-defined projectively. Under the transition $A(m)=u^{-1}mv$,
$$
\mathcal D(A(m),A(n))
=\operatorname{Ad}(v^{-1})\mathcal D(m,n).
\tag{42}
$$

At each $m$, take $n$ distributed according to the normalized restriction of $\nu$ to $B(m,r_j)$, and form the law $\eta_j(m)$ of this direction.

Extract a weak-* limiting probability kernel $\eta(m)$ on $\mathbb P(\mathfrak{sl}_2)$.

The kernel satisfies the equivariance relation
$$
\eta(M(Tx))=
\operatorname{Ad}(\rho_X(a(x))^{-1})_*\eta(M(x)).
\tag{43}
$$

Here is the justification for equivariance. For a fixed transition symbol the source and target distributions of the matrix conditioned on that symbol are both absolutely continuous with respect to $\nu$. Differentiation of their Radon–Nikodym densities allows us to replace the normalized $\nu$-restrictions by the normalized conditional restrictions with vanishing total variation error at small radii. The transition is bi-Lipschitz on projective matrix space. Its image of a ball is trapped between concentric balls of radii $r_j/C$ and $Cr_j$. Equation (41) says that replacing this image by the ordinary target ball also has vanishing error. Now use (42) and pass to the weak-* limit.

This constructs an invariant probability distribution of infinitesimal directions over the original trajectories, with direction independent of the trajectory conditional on $M$.

In coordinates placing the endpoints $p,f$ at $0,\infty$, the adjoint action has three one-dimensional Lyapunov spaces represented by
$$
\frac{\partial}{\partial z},
\qquad
z\frac{\partial}{\partial z},
\qquad
z^2\frac{\partial}{\partial z}.
$$

Their exponents are distinct, namely $-\chi,0,\chi$, up to normalization of logarithms.

An invariant projective probability must be supported on the three corresponding lines. In fact a ratio of two nonzero moving coordinates would have a nonzero linear drift in its logarithm, contradicting recurrence.

Every one of those three fields has at least one of $f,p$ among its zeros.

However, conditional on $M$, both $f$ and $p$ have nonatomic laws, since $s_+=s_-=h_0>0$. And the sampled direction is independent of them given $M$.

A nonzero projective vector field has at most two zeros.

This is a contradiction.

The matrix law is therefore purely atomic. Ergodicity makes its support a single countable orbit.

We have proved the central dynamical result.

## Theorem 2 — Projective incidence rigidity

Let an ergodic invariant probability on the compactified skew product (5) satisfy the incidence relation (6).

If
$$
H(x_0\mid P,M)>0,
$$
then the matrix distribution is supported on a single countable orbit of nonsingular projective transformations.

Moreover,
$$
H(x_0\mid P,M)=h_\mu(T).
\tag{44}
$$

The whole geometric dimension argument now reduces to applying this theorem to a carefully chosen limiting measure.

---

# 10. From a smooth coincidence set to an invariant incidence measure

Let $\varphi$ be a $C^1$ diffeomorphism on a compact local boundary interval, and put
$$
E=\{x:h(x)=\varphi(x)\}.
$$

Suppose its upper box dimension is $d>0$.

Choose a sequence $R\to\infty$ and maximal separated sets $E_R\subset E$ at scale $2^{-R}$, so that
$$
\log_2|E_R|=(d-o(1))R.
\tag{45}
$$

Use finitely many initial coding rectangles and appropriate lifts to code these rays. Passing to one of finitely many pieces does not affect the exponential rate. The coding can be chosen so that the forward endpoint is the selected point of $E_R$.

For $z\in E_R$, let $J_z$ be the affine first jet of $\varphi$ at $z$, written as a projective transformation in fixed affine coordinates:
$$
J_z(u)=\varphi(z)+\varphi'(z)(u-z).
\tag{46}
$$

Thus
$$
J_z(z)=h(z).
$$

Start the skew product at the coded ray with matrix $J_z$.

### 10.1. The matrix at time $n$ is asymptotically determined by the prefix

This is where the $C^1$ hypothesis is used.

Write
$$
G=\rho_X(g_n),\qquad G'=\rho_Y(g_n).
$$

For an occupied prefix, let $r$ and $r'$ denote the source and target forward-cylinder scales. Choose one coincidence point $z_0$ in the prefix. Let $A,B$ be the affine coordinate normalizations taking $z_0,h(z_0)$ respectively to zero and dividing by $r,r'$.

The normalized Möbius transformations $AG$ and $BG'$ belong to fixed compact families. This is the usual bounded-distortion description of Markov cylinders. One can also see it directly from the singular value decomposition of the deck transformations, since the terminal endpoint coordinates stay a definite distance from the backward direction.

For each coincidence $z$ in that prefix, Taylor's estimate gives
$$
BJ_zA^{-1}(u)
=\frac{r}{r'}
\left(\varphi'(z)u+O(\omega(Cr))\right),
\tag{47}
$$
where $\omega$ is the modulus of continuity of $\varphi'$.

Because $\varphi'$ is bounded above and away from zero on the compact local interval, these affine maps have vanishing diameter as a family in **projective matrix space**, uniformly in the scale ratio $r/r'$.

This remains true when the scale ratio tends to zero or infinity. Compactification is useful precisely for handling those cases.

Multiplying by the two compact normalized families gives
$$
\operatorname{diam}
\{(G')^{-1}J_zG:z\in E_R
\text{ occupying the prefix}\}
=o(1)
\tag{48}
$$
as the prefix length tends to infinity, uniformly over the prefixes.

Thus although the original jet $J_z$ depends on the entire endpoint, its transported version at a late time is predictable to any fixed projective accuracy from the word already read.

### 10.2. Stop at geometric scale

Stop each trajectory at the first prefix whose geometric cylinder diameter is smaller than $2^{-R}$, using a fixed extra multiplicative safety factor.

Call this stopping time $\tau_R$.

The positive uniform hyperbolicity bounds give
$$
cR\le\tau_R\le CR
$$
and, up to bounded errors in the cylinder-size convention,
$$
S_{\tau_R}r_X=R\log2+O(1).
\tag{49}
$$

The stopped prefixes distinguish all selected points because of the separation of $E_R$.

Put the uniform probability distribution on the starting points $E_R$, and form the normalized occupation measure
$$
\widehat\mu_R=
\frac{1}{\mathbb E\tau_R}
\mathbb E_{z\in E_R}
\sum_{j=0}^{\tau_R(z)-1}
\delta_{\widehat T^j(x_z,J_z)}.
\tag{50}
$$

Every weak limit $\widehat\mu$ is invariant. The defect of invariance in (50) is bounded by $2/\mathbb E\tau_R$.

Every limit satisfies the incidence relation because that relation holds initially and is invariant and closed.

The crucial entropy inequality is
$$
H_{\widehat\mu}(x_0\mid P,M)\ge d\,\chi_X(\widehat\mu).
\tag{51}
$$

To prove it, the stopped-word entropy is
$$
\log_2 |E_R|
$$
by injectivity of the stopped coding. Expand it by the prefix chain rule.

At each prefix the conditional entropy of the next symbol contributes to that sum. Under the occupation measure, conditioning on a fixed finite past and on a fixed sufficiently regular finite partition of the current matrix cannot reduce the total by more than $o(\mathbb E\tau_R)$. Indeed, full prefixes provide at least as much symbolic information as the fixed finite past, and (48) means the current matrix partition is asymptotically determined by the prefix, except near the partition boundaries. Choose partitions with boundaries of zero limiting mass. The bounded initial portion of the trajectories is negligible.

Consequently, for each fixed finite conditioning,
$$
H_{\widehat\mu_R}(x_0\mid
\text{finite past},\text{matrix partition})
\ge
\frac{\log_2|E_R|}{\mathbb E\tau_R}-o(1).
$$

Pass to the limit, then increase the conditioning to the full past and matrix. Equations (45) and (49) give (51).

Because the ergodic-component information is measurable from the past of the skew-product trajectory, and that past is determined by $P,M$, the conditional entropy in (51) decomposes over the ergodic components.

There is therefore an ergodic component satisfying
$$
s_+\ge d\chi_X>0.
\tag{52}
$$

By Theorem 2 its matrix law is atomic.

This is the bridge from fractal geometry to surface geometry.

---

# 11. Recovering a common subgroup

Fix an atom $M_0$ of the matrix distribution.

Its stabilizer is
$$
K_{M_0}=
\{\gamma:
\rho_Y(\gamma)=
M_0\rho_X(\gamma)M_0^{-1}\}.
$$

The countable orbit of $M_0$ is the coset space $\Gamma/K_{M_0}$. Thus the matrix variable is an equivariant label for the cover corresponding to this subgroup.

An invariant probability on the skew product gives a finite invariant probability on the geodesic flow of
$$
K_{M_0}\backslash\mathbb H^2.
$$

Its metric entropy per unit $X$-time is
$$
\frac{h_0}{\chi_X}
$$
under our choice of entropy units.

That entropy is at most $\delta_X(K_{M_0})$.

For the latter assertion one can count recurrent symbolic words to the same rectangle and matrix atom. A positive-probability set of typical words of length $n$ returning there contains $2^{n(h_0-o(1))}$ distinct words. Their deck elements belong to the stabilizer subgroup and have $X$-displacement at most $n\chi_X\log2+o(n)$. Bounded multiplicity of the Markov coding gives only subexponential overcounting.

From (44) and (52),
$$
d\le\frac{h_0}{\chi_X}
\le\delta_X(K_{M_0})
\le D(X,Y).
\tag{53}
$$

This proves the upper-box inequality in Theorem 1.

### The lower bound

For every common subgroup $K_M$, the transformations $\rho_Y(\gamma)$ and $M\rho_X(\gamma)M^{-1}$ have identical fixed points for $\gamma\in K_M$.

The attracting fixed points are dense in the limit set of a nonelementary subgroup, so
$$
h=M\quad\text{on }\Lambda_X(K_M).
$$

The Hausdorff dimension of the radial limit set of a Fuchsian group is its critical exponent, with the usual nonelementary hypothesis. Alternatively, one may approximate the critical exponent by those of finitely generated convex-cocompact subgroups.

Hence
$$
\dim_H\{h=M\}\ge\delta_X(K_M).
\tag{54}
$$

Taking suprema proves (2).

### Attainment

The same compactness argument gives attainment when $D(X,Y)>0$.

Choose a sequence of common convex-cocompact subgroups whose exponents tend to $D$. Their Bowen–Margulis probabilities lift to the incidence skew product with countable matrix labels.

For each such lift, $s_+=h_0$, since knowing a countable variable initially does not reduce the entropy rate. One proves that assertion by first truncating the countable variable to finitely many values with arbitrarily small exceptional mass.

The functional
$$
\widehat\mu\longmapsto s_+(\widehat\mu)
$$
is upper semicontinuous on the compact space of invariant incidence probabilities. Indeed it is the infimum of the finite-length conditional entropy expressions in (8), with finite regular partitions approximating the matrix variable.

Take a limit of the lifted measures. It satisfies
$$
s_+\ge D\chi_X.
$$
Select an ergodic component with the same inequality. Theorem 2 and (53) force equality and produce a common subgroup of exponent $D$.

This also proves that the largest dimension in (2) is realized by a Möbius map whenever it is positive.

---

# 12. A uniform gap below dimension one

There is a further consequence which surprised me.

For a fixed marked hyperbolic metric $X$, I obtain
$$
\boxed{\qquad
\sup_{Y\ne X}D(X,Y)<1.
\qquad}
\tag{55}
$$

In particular, smoothly approximating $X$ by distinct hyperbolic metrics does not make their maximal smooth coincidence dimension tend to one.

This is stronger than the individual assertion $D(X,Y)<1$.

Here is the argument.

Suppose otherwise that $Y_j\ne X$ and that there are common subgroups with critical exponents tending to one.

Use convex-cocompact approximations as before. Let $\mu_j$ be the projected measures on the fixed symbolic coding of $X$, and let $M_j$ be their countable matrix labels.

The measures $\mu_j$ converge, after passage to a subsequence, to the maximal-entropy measure for the $X$-flow. On the coding this is the relevant equilibrium measure $\mu_*$ for the negative roof potential. It has local product structure.

Write $\eta_j$ for the random conditional law of the entire symbolic sequence given the matrix label and current rectangle.

The advantage of $\eta_j$ over the matrix itself is that it takes values in the fixed compact space of probability measures on the symbolic shift, even though $Y_j$ varies.

The identities
$$
s_+(\mu_j,M_j)=s_-(\mu_j,M_j)=h_{\mu_j}(T)
$$
imply, for every fixed future block length $l$ and finite conditioned past,
$$
H(F^l\mid\text{finite past},\eta_j)
\ge l h_{\mu_j}(T),
\tag{56}
$$
using the indexing in which the current rectangle is part of the past. The reversed inequality holds in the other direction.

Pass to a joint weak limit of the sequence and its conditional law. Let the finite conditioning increase to the whole past and the whole future respectively.

Since the limiting base measure is the entropy maximizer, equality is forced. Consequently the limiting conditional-law variable $\eta$ is independent of the future given the past, and independent of the past given the future.

For every continuous test function $q$ on the space of sequence laws, the conditional expectation of $q(\eta)$ given the whole sequence is therefore both past measurable and future measurable.

The equilibrium measure has local product structure in every current rectangle. Any function which is both past and future measurable is consequently constant on each rectangle.

The defining identity of the conditional law
$$
\mathbb E[u(x)\mid\eta]=\int u\,d\eta
$$
passes to the limit by testing with continuous functions of $\eta$.

Thus the limiting $\eta$, on a fixed rectangle, is the full equilibrium conditional law of that rectangle.

In particular, for some fixed nonempty interval $I$ of forward endpoints, there are actual projective transformations $M_j$ for which the coincidence sets of $h_j$ with $M_j$ become dense in $I$.

Postcompose the target structures by $M_j^{-1}$. Write the resulting representations as $\sigma_j$ and their boundary maps as $k_j$. We have obtained
$$
k_j\longrightarrow\mathrm{id}
\quad\text{uniformly on }I
\tag{57}
$$
by monotonicity, and each $k_j$ fixes a subset of $I$ whose mesh tends to zero.

### 12.1. The representations must converge

If $\gamma$ maps some open subinterval of $I$ into $I$, equivariance and (57), evaluated on three distinct points of that interval, give
$$
\sigma_j(\gamma)\longrightarrow\rho_X(\gamma).
$$

Such return elements generate $\Gamma$.

Indeed, for an arbitrary $g\in\Gamma$, choose a hyperbolic element with attracting endpoint in $I$, and take a sufficiently high power $a$ such that both $a$ and $ag$ send some subinterval of $I$ into $I$. Then $g=a^{-1}(ag)$.

Hence $\sigma_j\to\rho_X$ on the whole group.

It follows that $k_j\to\mathrm{id}$ uniformly on the entire circle, using convergence of the attracting endpoints of a dense family of hyperbolic elements and monotonicity.

### 12.2. Normalize the first nontrivial deformation

Choose a fixed finite generating set and let
$$
t_j=\max_g\|\sigma_j(g)-\rho_X(g)\|
$$
over these generators, using local matrix coordinates.

Then $t_j>0$ and $t_j\to0$. After passing to a subsequence, their normalized first-order variations converge and at least one generator has nonzero limiting variation.

In local angular coordinates define
$$
w_j(x)=\frac{k_j(x)-x}{t_j}.
$$

These functions are uniformly bounded and equicontinuous. One can establish this directly from the expanding group action.

Cover the circle by finitely many small arcs on each of which an inverse branch of a fixed group element is a contraction, with derivative bounded by some $\lambda<1$. On the corresponding target arcs equivariance gives
$$
w_j(x)=a_j(y)w_j(y)+b_j(y),
\qquad y=g^{-1}x,
\tag{58}
$$
with $|a_j|\le\lambda'<1$, bounded equicontinuous coefficients $a_j$, and bounded equicontinuous $b_j$ from the normalized generator variations.

The supremum inequality from (58) bounds $\|w_j\|_\infty$. The corresponding modulus-of-continuity inequality, iterated a fixed large number of times and then letting the initial distance tend to zero, gives equicontinuity. The finite cover ensures uniform branch constants.

Extract a uniformly convergent subsequence with limit $w$.

Because the $k_j$ have exact fixed points becoming dense in $I$,
$$
w|_I=0.
$$

Differentiate equivariance along this subsequence. For every return element $\gamma$ considered above the infinitesimal variation of $\rho_X(\gamma)$ must vanish on an open interval. An infinitesimal projective transformation vanishing on an interval is identically zero.

Since these elements generate $\Gamma$, all generator variations vanish. This contradicts the normalization of $t_j$.

That proves the gap (55).

The argument appears to work uniformly for $X$ ranging over a compact part of Teichmüller space, by taking a convergent subsequence of the reference structures and using the corresponding continuous family of length cocycles and boundary identifications.

---

# 13. Examples realizing every dimension between zero and one

The preceding gap depends on the reference surface. There cannot be a universal constant smaller than one valid over the whole of Teichmüller space.

In fact the full range of dimensions occurs.

## Theorem 3 — Realizability

For every $a\in(0,1)$, there are two distinct closed marked hyperbolic surfaces of the same prescribed genus, at least two, whose boundary conjugacy has maximal smooth coincidence dimension exactly $a$.

### Construction

Take a pants decomposition. Give every cuff the same length $b$, and glue the pairs of pants with arbitrary fixed twist parameters to obtain $X_b$.

Let $Y_b$ be obtained by a generic nonzero earthquake supported on the pants decomposition, with positive weights on every cuff.

The metrics agree on each pair of pants.

For any closed curve crossing the decomposition, its length along this earthquake is strictly convex. Therefore it can agree with its original length for at most one positive earthquake time.

There are countably many closed curves. Choose a positive earthquake time avoiding all those exceptional times.

For this choice,
$$
\ell_{X_b}(\gamma)=\ell_{Y_b}(\gamma)
$$
holds exactly for curves supported in the pants pieces, including the peripheral curves.

If the two holonomies agree on a subgroup $K$, every element of $K$ is elliptic in the Bass–Serre tree dual to the pants decomposition.

Any nonelementary such subgroup fixes a common vertex. One proof is to take two noncommuting elements. The fixed subtrees of any two elements must intersect, since otherwise their product would be hyperbolic on the tree. A noncommuting pair cannot fix a common edge because edge stabilizers are cyclic. The finite-subtree intersection property then forces every other element to fix the same vertex.

Thus all nonelementary common subgroups are contained in pants groups.

Conversely, the pants groups themselves are common-holonomy groups.

If $\delta(b)$ denotes the exponent of the hyperbolic pair of pants with all three boundary lengths equal to $b$, we obtain
$$
D(X_b,Y_b)=\delta(b).
\tag{59}
$$

### As $b\to\infty$

The equal-cuff pants group is the orientation-preserving subgroup of a reflection group in three pairwise disjoint geodesics whose pairwise distances are $b/2$.

Successive distinct crossed reflection walls are at distance at least $b/2$. The number of reduced reflection words of length $n$ grows like $2^n$. It follows that
$$
\delta(b)\le \frac{2\log2}{b}.
\tag{60}
$$
Hence $\delta(b)\to0$.

### As $b\to0$

The pants approach a triply punctured sphere.

One can verify convergence of the exponent to one using the bottom of the spectrum. Extend the pants to the complete convex-cocompact surface by attaching three funnels.

Take a test function equal to one on the pants and decreasing to zero over a unit collar of each funnel. The pants have area $2\pi$, while the total energy of the test function is $O(b)$.

Thus
$$
\lambda_0\le Cb.
$$
The Patterson–Sullivan spectral formula implies that, for small $b$, the exponent is greater than $1/2$ and
$$
\lambda_0=\delta(b)(1-\delta(b)).
$$
Consequently $\delta(b)\to1$.

The exponent is continuous for $b>0$, for example by the smooth convex-cocompact deformation theory, or by bilipschitz comparison of nearby metrics on the compact cores and the corresponding funnels.

The intermediate value theorem now yields every $a\in(0,1)$.

This example gives a reasonably concrete interpretation of the exceptional-set dimension. It can literally be the dimension of the limit set of a pair of pants.

---

# 14. Uncountably many coincidences can survive when the dimension is zero

Here is the part that I find particularly counterintuitive.

Even for a generic pair $X,Y$ satisfying (3), one can find uncountably many points of coincidence with a single projective transformation.

In fact there are generically such transformations in a suitable one-parameter family.

Choose a compact interval in affine coordinates on which $h$ is finite and increasing. Define
$$
F(x)=h(x)-x.
$$

Assume $X\ne Y$.

## 14.1. The function $F$ is nowhere monotone

There are elements $\gamma,\eta\in\Gamma$ with
$$
\ell_Y(\gamma)>\ell_X(\gamma),\qquad
\ell_Y(\eta)<\ell_X(\eta).
\tag{61}
$$

Otherwise one marked hyperbolic length spectrum would dominate the other everywhere, contradicting the usual rigidity for the Thurston Lipschitz metric on closed surfaces.

The attracting fixed points of conjugates of either of these elements are dense in the boundary.

Take an attracting fixed point $\xi$ of a conjugate of $\gamma$ in an arbitrary open interval. For a point $z$ near it,
$$
\frac{h(\gamma^n z)-h(\xi)}
     {\gamma^n z-\xi}
\asymp
e^{-n(\ell_Y(\gamma)-\ell_X(\gamma))}.
$$
The ratio tends to zero.

For the element with the opposite length inequality the corresponding ratio tends to infinity.

It follows that $F=h-\mathrm{id}$ has increments of both signs in every open interval.

The same argument works for $h-M_0$ with any fixed increasing Möbius function $M_0$ on a local chart.

## 14.2. Baire-generic fibers are perfect

A continuous nowhere-monotone real function on a compact interval has a perfect fiber for a residual set of values in the interior of its range.

Here is the argument.

For every rational compact subinterval $J$, consider the set of values with exactly one preimage in $J$.

This set is nowhere dense. Given any open value interval, either a smaller interval misses the range on $J$, or there is a smaller domain interval inside $J$ mapping into that value interval. Nowhere monotonicity gives a strict up-and-down or down-and-up configuration there. Two distinct subarcs then cover a common nonempty open interval of values.

Thus every open value interval contains a smaller one on which there is no unique preimage in $J$.

Taking the countable union over all such $J$ excludes all values with an isolated interior preimage. Exclude also the two endpoint values.

The remaining fibers are compact, nonempty and have no isolated points. They are perfect and therefore uncountable.

Applying this to $F$, for a residual set of $c$ in the interior of its range,
$$
\{x:h(x)=x+c\}
$$
is perfect and uncountable.

## 14.3. Almost every fiber is finite

The function $F=h-\mathrm{id}$ has bounded variation.

The Banach indicatrix theorem implies
$$
\int_{\mathbb R}\#F^{-1}(c)\,dc
=\operatorname{Var}(F)<\infty.
$$
In particular almost every fiber is finite.

Thus the same one-parameter family exhibits two opposite typical behaviors.

| Meaning of typical | Coincidence set of $h$ with $x\mapsto x+c$ |
|---|---|
| Lebesgue almost every $c$ | Finite |
| Baire-generic $c$ in the range | Perfect and uncountable |
| Generic surface pair, every $c$ | Upper box dimension zero |

One can even exclude the countably many translations which generate a nontrivial common subgroup.

For a fixed $\gamma\ne1$, at most one translation $M_c(x)=x+c$ can satisfy the conjugacy relation for $\gamma$. Two such translations would differ by a nontrivial parabolic commuting with a hyperbolic element, which is impossible.

Hence there are perfect uncountable coincidence sets for which the corresponding translation itself has trivial stabilizer.

This demonstrates why positive Hausdorff dimension is a natural threshold in the rigidity theorem. Mere uncountability is much too weak.

---

# 15. A consequence for differentiability along arbitrary subsets

The result also has a formulation which does not mention comparison functions.

Suppose $E\subset S^1$ and $h$ has a relative derivative along $E$,
$$
\lim_{\substack{y\to x\\y\in E}}
\frac{h(y)-h(x)}{y-x}=a(x)\in(0,\infty)
\qquad(x\in E).
\tag{62}
$$

Then, for Borel $E$,
$$
\boxed{\dim_HE\le D(X,Y).}
\tag{63}
$$

Indeed, if $\dim_HE>D(X,Y)$, choose a Frostman probability on a compact subset of $E$ with exponent larger than $D(X,Y)$.

By Lusin's theorem, the relative derivative is continuous on a compact subset of positive probability. By Egorov's theorem, after a further positive-probability restriction the convergence in (62) is uniform. Restrict also to a region where the derivative is bounded above and below.

The resulting function and derivative satisfy the one-dimensional Whitney $C^1$ extension conditions. They extend to a $C^1$ function with positive derivative in a neighborhood of the compact subset.

This contradicts Theorem 1.

For generic pairs of hyperbolic metrics this says something strikingly stronger than the usual singularity assertion.

> There is no positive-Hausdorff-dimensional subset on which the boundary map is differentiable in the relative sense with finite nonzero derivative at every point.

The differentiation is allowed to ignore every point outside the exceptional set.

---

# 16. Why the nonzero derivative condition matters

One should resist the temptation to replace the $C^1$ diffeomorphisms in Theorem 1 by arbitrary $C^1$ functions.

For a distinct pair of metrics the boundary map has derivative zero almost everywhere.

Take a positive-Lebesgue-measure compact subset on which these zero-derivative estimates hold uniformly, using Egorov's theorem. Its restriction satisfies the Whitney $C^1$ condition with prescribed derivative zero.

It therefore agrees on that positive-measure compact set with a $C^1$ function.

Consequently,
$$
\sup_{\varphi\in C^1}
\dim_H\{h=\varphi\}=1
$$
if flat comparison functions are permitted.

This produces a sharp distinction.

| Allowed comparison | Maximal coincidence dimension |
|---|---:|
| Möbius transformations | $D(X,Y)$ |
| $C^1$ diffeomorphisms | $D(X,Y)$ |
| Arbitrary $C^1$ functions | $1$ |

In geometric language the graph of $h$ possesses many smooth coincidences in horizontal and vertical directions, but the nondegenerate smooth coincidences are governed by common hyperbolic geometry.

---

# 17. What seems most reusable

The particular theorem concerns boundary maps of hyperbolic surfaces, but the larger mathematical idea is this.

Suppose a probability distribution of geometric transformations has conditional measures supported on special families of straight lines. Assume that through a typical transformation there are many possible such lines and that their directions span the ambient space.

There are two competing ways to compute the dimension of the transformation distribution.

* A finite number of observations determine a transformation, providing an upper bound.
* Transverse conditional distributions force entropy in independent spatial directions, providing a lower bound.

In this problem the two bounds agree exactly.

The equality case forces independence of coordinates under magnification. Requiring that independence in several different bases is so restrictive that one obtains absolute continuity, unless the original distribution has zero information dimension.

A further invariant-direction argument rules out the latter possibility for a nonatomic measure.

Schematically the mechanism is
$$
\begin{gathered}
\text{positive-dimensional smooth coincidence}\\
\Downarrow\\
\text{stationary projective incidence distribution}\\
\Downarrow\\
\text{entropy equality in three transverse directions}\\
\Downarrow\\
\text{local products in four incompatible bases}\\
\Downarrow\\
\text{atomic distribution of projective transformations}\\
\Downarrow\\
\text{common hyperbolic geometry}.
\end{gathered}
$$

This suggests several directions beyond surfaces.

### A. Intersections of dynamically defined fractals with smooth curves

For two conformal repellers with a topological conjugacy, one can ask when the graph of that conjugacy has positive-dimensional intersection with a transverse smooth curve.

The projective structure makes the conditional line geometry particularly effective here. For more general systems the conditional fibers might be curved, and one would need a nonlinear version of the local product lemma.

### B. Boundary rigidity for Kleinian groups

For higher-dimensional sphere boundaries, first-order contact with a conformal transformation gives a special family of parabolic transformation parameters. The dimension count and the number of observations needed to reconstruct a transformation change.

The existence of enough transverse conditional fibers is the central geometric question in that setting.

### C. Individual coincidence sets

The theorem estimates the largest dimension possible over all comparison maps.

A stronger possible statement would identify the dimension for a fixed Möbius transformation:
$$
\dim_H\{h=M\}\stackrel{?}{=}\delta_X(K_M).
$$

I do not have a proof of this. The invariant process constructed by magnifying that particular coincidence set might concentrate on another matrix orbit contained in the closure of the original orbit.

The argument does give the upper bound
$$
\overline{\dim}_{\mathrm B}\{h=M\}
\le
\sup_{N\in\overline{\Gamma\cdot M}\cap G}
\delta_X(K_N).
\tag{64}
$$
In particular one has equality for an individual $M$ when its orbit is closed in the nonsingular matrix space.

### D. The optimal uniform gap

For a fixed $X$, define
$$
\varepsilon(X)=1-\sup_{Y\ne X}D(X,Y).
$$

The argument in Section 12 gives positivity but no effective estimate.

It would be interesting to bound $\varepsilon(X)$ in terms of genus, systole, the geometry of the thick part of moduli space, or the largest critical exponent of proper geometrically embedded subsurfaces.

The pants construction proves that a genus-only positive lower bound is impossible.

---

# 18. Proof status and references

I have tried to separate the standard inputs from the proposed new arguments.

The principal points which I would want checked in a serious independent review are the following.

1. The conditional entropy reconstruction estimates (17)–(21), especially their uniformity on the affine line charts.
2. The order of limits in the product-distribution argument. The finite direction bins must be fixed before averaging over small scales.
3. The stopped affine-copy argument excluding atomic tangent marginals. Ordinary nonatomicity of the original line measures alone would be insufficient.
4. The compatibility of the four normalized parent measures on a common open neighborhood.
5. The compactness argument yielding the uniform gap when the target metric varies.

The proof above includes explicit arguments for these points. They are nevertheless the places at which the main research risk is concentrated.

These classical references provide background. The bibliography is preliminary.

* R. Bowen, *Symbolic dynamics for hyperbolic flows*, American Journal of Mathematics **95** (1973), 429–460.
* M. Ratner, *Markov partitions for Anosov flows on $n$-dimensional manifolds*, Israel Journal of Mathematics **15** (1973), 92–114.
* R. Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*, Lecture Notes in Mathematics 470, Springer, 1975.
* D. Sullivan, *The density at infinity of a discrete group of hyperbolic motions*, Publications Mathématiques de l'IHÉS **50** (1979), 171–202.
* D. Sullivan, *Related aspects of positivity in Riemannian geometry*, Journal of Differential Geometry **25** (1987), 327–351.
* C. J. Bishop and P. W. Jones, *Hausdorff dimension and Kleinian groups*, Acta Mathematica **179** (1997), 1–39.
* P. Scott, *Subgroups of surface groups are almost geometric*, Journal of the London Mathematical Society **17** (1978), 555–565, with the later correction.
* S. P. Kerckhoff, *The Nielsen realization problem*, Annals of Mathematics **117** (1983), 235–265.
* H. Whitney, *Analytic extensions of differentiable functions defined in closed sets*, Transactions of the American Mathematical Society **36** (1934), 63–89.
* M. Hochman, *Dynamics on fractals and fractal distributions*, for the broader framework of probability distributions on magnified measures. The entropy and local product argument above is presented directly instead of invoking a general projection theorem.

---

## My assessment

I think the most appealing statement to extract from this work is the following.

> **Proposed smooth coincidence theorem.** Let $h$ be the boundary conjugacy between two closed marked hyperbolic surfaces. If $h$ agrees with a $C^1$ diffeomorphism on a set of positive Hausdorff dimension, then the surfaces contain a common isometric subsurface in a finite cover. The maximal possible coincidence dimension is the largest critical exponent of a common holonomy subgroup.

And the most accessible consequence is this one.

**For generic hyperbolic surfaces, the boundary conjugacy can agree with a smooth diffeomorphism at uncountably many points, even on a perfect set, but those coincidences always have dimension zero.**

That is the result I would pursue first. It connects the classical singularity theorem for boundary conjugacies to a much more precise geometric description of their exceptional sets, and the proof introduces a potentially useful entropy rigidity phenomenon that extends beyond the original length-cone setting.
