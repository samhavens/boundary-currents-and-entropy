# Positive-entropy faces of joint hyperbolic length cones

I get an affirmative answer to the common-holonomy question, with a distinction between the subgroup and subsurface versions of the question.

**The key to arbitrary mixed signs is an atomicity argument using projectivized infinitesimal motions of the Möbius identifications.** It avoids having to find the first nonvanishing signed moment in a variation of cross-ratios. In fact, the atomicity argument does not use the signs of the coefficients at all.

I also get a mixed-sign construction in which the common subgroup has intersecting translates of its convex hull. Consequently, a classification by common embedded isometric subsurfaces would be false in general, already with four active metrics.

I give the arguments below as a research proof. The classification and the mixed-sign construction are deductions here, rather than results I am attributing to the two preprints in the question. I have included the technical ingredients on which the deductions depend.

---

## 1. Statements

Let \(S\) be a closed oriented surface of genus at least two, let \(\Gamma=\pi_1(S)\), and let
\[
\rho_i:\Gamma\longrightarrow G=\mathrm{PSL}_2(\mathbb R)
\]
be the marked holonomies of distinct hyperbolic metrics \(X_i\).

Write
\[
H=\sum_{i=1}^d h_i\ell_i,\qquad H\geq 0
\]
on geodesic currents, with \(H\ne0\). Discard the zero coefficients when discussing the partition below.

A partition \(\mathcal P\) of the active indices will be called balanced if
\[
\sum_{i\in B}h_i=0\qquad(B\in\mathcal P).
\]

For each block choose a representative \(b=b(B)\), and choose \(M_i\in G\), with \(M_b=1\). Define the simultaneous equalizer
\[
K(\mathcal P,M)=
\left\{\gamma\in\Gamma:
\rho_i(\gamma)=M_i\rho_b(\gamma)M_i^{-1}
\quad\text{for every }i\in B,\ B\in\mathcal P
\right\}.
\tag{1}
\]

### Theorem A — Geometric classification

An ergodic positive-entropy geodesic-flow probability measure is a contact for \(H\) if and only if it admits a finite invariant lift to the geodesic flow of the cover associated to a group (1) for a balanced partition.

In the forward direction the group is nonelementary.

In particular, the following are equivalent.

1. There exists a positive-entropy contact.
2. There exists a balanced partition and a nonelementary simultaneous equalizer.
3. There exists a balanced partition and a free rank-two subgroup on which the active holonomies are conjugate within every block.
4. In a finite cover of \(S\), there is a compact hyperbolic subsurface of negative Euler characteristic on which the lifted metrics are marked-isometric within every block.

In statement 4 the subsurface is understood through its geodesic representatives in the different metrics.

The use of a finite cover in statement 4 is important.

### Theorem B — One negative coefficient

Suppose precisely one active coefficient is negative, and suppose a positive-entropy contact exists.

Then all the active coefficients belong to a single block, and the maximal common-holonomy groups have convex hulls with pairwise disjoint interiors, up to the action of \(\Gamma\).

Their convex cores are compact and project to finitely many isometric subsurfaces of \(S\), with disjoint interiors. Boundary components can be identified in the projection, as happens when one cuts along a nonseparating geodesic.

Every ergodic positive-entropy contact is carried by one of these common subsurfaces.

In particular this answers the triple question. For three distinct marked metrics, every positive-entropy boundary contact lies on the diagonal and comes from a common isometric subsurface.

### Theorem C — Mixed signs genuinely differ

For every prescribed balanced coefficient vector having at least two positive and at least two negative entries, there exist distinct marked hyperbolic metrics on a closed surface for which

* \(H\geq0\) on all currents;
* \(H\) has positive-entropy contacts;
* some such contacts are carried by a common free subgroup whose convex hull has intersecting translates;
* those contacts are not carried by any common embedded isometric subsurface of the original surface.

The construction below works on a surface of genus three.

Thus the subgroup classification is sharp in a geometric sense. The obstruction to an embedded subsurface classification is real.

---

## 2. Coding and the cross-ratio inequality

I use a finite Markov coding of the geodesic flow of a reference metric. After recoding, it consists of a two-sided shift of finite type \((\Sigma,T)\), a positive Hölder roof, and a locally constant edge cocycle
\[
a(x)\in\Gamma.
\]

Choose lifts of the rectangles. Write \(f_i(x),p_i(x)\) for the forward and backward endpoints in the \(i\)-th copy of the hyperbolic plane.

The future determines \(f_i\), the past determines \(p_i\), and
\[
f_i(Tx)=\rho_i(a(x))^{-1}f_i(x),\qquad
p_i(Tx)=\rho_i(a(x))^{-1}p_i(x).
\tag{2}
\]

Here and below the current rectangle is included in either half of the itinerary when necessary.

There are Hölder length cocycles \(r_i\) on the coding whose sums on periodic words are the corresponding translation lengths. One can take boundary-derivative or Busemann cocycles. If \(\mu\) is the ergodic symbolic probability lifted from the given flow measure, put
\[
L_i=\int r_i\,d\mu>0,\qquad h_\mu(T)>0.
\]
The contact condition is
\[
\int \sum_i h_i r_i\,d\mu=0.
\tag{3}
\]

The common change of normalization between flow and symbolic measures is immaterial.

### 2.1. Recurrent contact lines

Call an oriented line a limiting contact line if it is approached by axes of elements \(\gamma_n\) satisfying
\[
\min_i\ell_i(\gamma_n)\longrightarrow\infty,\qquad
H(\gamma_n)\longrightarrow0.
\tag{4}
\]

The endpoints in every factor are understood using the boundary conjugacies.

Almost every line of the given lifted measure is a limiting contact line.

Indeed, apply Atkinson recurrence to the zero-mean Hölder function
\[
r_H=\sum h_i r_i.
\]
There are return times \(n_k\to\infty\) with
\[
T^{n_k}x\longrightarrow x,\qquad
S_{n_k}r_H(x)\longrightarrow0.
\]
Close the return words periodically. The Hölder error in the sum tends to zero, since an agreement of radius \(m\) at the return gives a geometrically summable error \(O(\theta^m)\). The endpoints converge to those of the original line.

The set of limiting contact lines is closed, invariant under \(\Gamma\), and invariant under reversing orientation.

### 2.2. Pairing two lines

Let \((p,f)\) and \((q,g)\) be two limiting contact lines, with the relevant endpoints distinct. Put
\[
R_i=
\left|
\frac{(f_i-q_i)(g_i-p_i)}
     {(f_i-p_i)(g_i-q_i)}
\right|.
\]

Then
\[
\boxed{\quad \sum_i h_i\log R_i\geq0.\quad}
\tag{5}
\]

To see this, choose approximating elements \(A_n,B_n\) as in (4), and choose positive-trace lifts. In each factor,
\[
e^{-\ell_i(A_n)/2}\rho_i(A_n)
\longrightarrow P_{f_i,p_i},
\]
where \(P_{f,p}\) is the rank-one projection onto \(f\) with kernel \(p\).

Consequently
\[
\ell_i(A_nB_n)-\ell_i(A_n)-\ell_i(B_n)
\longrightarrow
2\log|\operatorname{tr}(P_{f_i,p_i}P_{g_i,q_i})|
=2\log R_i.
\]
Apply \(H\geq0\) to \(A_nB_n\) and use (4).

The same proof gives the cyclic inequality for any number of limiting lines. We will only need the two-line inequality for the general classification.

---

## 3. The conditional Segre space

Write \(F\) for the complete future. Let \(\lambda_F\) be the conditional distribution of the past endpoint tuple given \(F\).

Choose homogeneous representatives of the endpoints, and define
\[
V=\bigotimes_{i=1}^d\mathbb R^2,\qquad
E(F)=
\operatorname{span}
\left\{
\bigotimes_i v(p_i):
p\in\operatorname{supp}\lambda_F
\right\}.
\tag{6}
\]

The dimension of \(E\) is almost surely constant, and
\[
E(TF)=
\left(\bigotimes_i \rho_i(a(x))^{-1}\right) E(F)
\quad\text{a.s.}
\tag{7}
\]

For precision, the conditional distribution at \(TF\) is a mixture over possible previous symbols. The branch corresponding to \(x\) gives inclusion of the transformed space into \(E(TF)\). Stationarity makes the dimensions equal almost surely and hence makes the inclusion equality.

This is the first part of the proposed argument.

### 3.1. The dilation subgroup of the stabilizer

At an actual sample \(x\), choose projective coordinates in each factor sending
\[
p_i(x)\mapsto0,\qquad f_i(x)\mapsto\infty.
\]

In these moving coordinates the cocycle is diagonal. Its projective action is
\[
z_i\mapsto s_i(x)z_i,
\qquad
\frac1n\log\prod_{k=0}^{n-1}s_i(T^kx)
\longrightarrow -L_i.
\tag{8}
\]

The sign in the exponent depends on the coding convention. Only the simultaneous dilation group matters.

Take a Plücker representative of the subspace \(E\) in these coordinates. Each Plücker coordinate transforms by a character of the diagonal group. For two nonzero coordinates the logarithm of their ratio is therefore changed by an additive cocycle with mean equal to the difference of their weights, evaluated at the \(L_i\).

A stationary finite-valued logarithmic ratio cannot grow with a nonzero linear drift. Equivalently, use recurrence on a set where the ratio and its reciprocal are bounded.

All nonzero Plücker coordinates have the same weight on the one-parameter group
\[
(z_i)_i\longmapsto(e^{tL_i}z_i)_i.
\]

It follows that \(E(F)\) is invariant under this group in the moving coordinates.

Disintegrating over \(F\) gives an important stronger formulation.

> For almost every \(F\), the stabilizer of \(E(F)\) contains the simultaneous dilation group with fixed points \((p_i,f_i)\) and speeds \(L_i\), for every \(p\) in the conditional support.

Passing from almost every \(p\) to the support uses closedness.

---

## 4. Entropy of the Segre space

We need two elementary information estimates. I spell them out because zero information dimension will be used again in the atomicity proof.

For a random variable \(Z\) in a compact finite-dimensional smooth space, let \(H_n(Z)\) denote the entropy of a regular partition at scale \(e^{-n}\). Equivalent choices of regular partitions change the estimates by \(O(1)\).

### Lemma 1

\[
H_n(E)=o(n).
\tag{9}
\]

**Proof.** Sample \(k\) independent conditional pasts given \(F\), and write \(P_j^m\) for their length-\(m\) words.

Conditional independence gives
\[
\begin{aligned}
I(F;P_1^m,\ldots,P_k^m)
&\leq\sum_{j=1}^k I(F;P_j^m)\\
&=k\bigl(H(P^m)-mh_\mu(T)\bigr)=o(m).
\end{aligned}
\tag{10}
\]
A bounded convention-dependent term at the present symbol has no effect.

For any \(\varepsilon>0\), first choose \(k\) large enough that with probability greater than \(1-\varepsilon\) the sampled Segre vectors span \(E\). This follows by increasing \(k\) and using the definition of the conditional linear span.

Next restrict to a further event losing at most \(\varepsilon\) on which a spanning minor is bounded away from zero. On this event the span can be estimated from the past words to accuracy \(O(e^{-cm})\), since the endpoint maps are Hölder and linear-span formation is uniformly smooth on the chosen rank chart.

Take \(m=Cn\) with \(C\) sufficiently large. Given these words, the scale-\(e^{-n}\) value of \(E\) is determined up to boundedly many cells off a set of probability \(2\varepsilon\). The total number of cells in the Grassmannian is at most \(e^{C'n}\).

The elementary conditional entropy estimate therefore gives
\[
H_n(E)\leq o(n)+O(1)+2\varepsilon C'n.
\]
Let \(\varepsilon\downarrow0\). ∎

### Lemma 2

Each endpoint \(f_i\) and \(p_i\) has positive lower information dimension, including after restriction to any event of positive measure. Moreover, the conditional past endpoint law given the future is nonatomic, and conversely.

Here is a justification of the coding detail involved in this statement.

In a fixed small rectangle, the map from one-sided admissible itineraries to the forward endpoint is uniformly finite-to-one. One can splice a fixed admissible past to such itineraries. Identical endpoints then give the same lifted oriented geodesic and the same local section point, so the finite multiplicity of the Markov coding applies.

If \(D\) bounds that multiplicity, compactness gives, for each fixed \(k\), a radius \(\delta_k>0\) such that a ball of radius \(\delta_k\) meets at most \(D\) distinct \(k\)-prefixes. Otherwise a limiting endpoint would have more than \(D\) itineraries.

The inverse branch maps expand distances by at most \(e^C\) per symbol. A ball of radius \(e^{-C'n}\), with \(C'>C\), can consequently meet at most
\[
D^{\lceil n/k\rceil}
\]
length-\(n\) words, up to a fixed initial factor, by applying the preceding observation successively along common prefixes.

Choose \(k\) large and use Shannon–McMillan–Breiman on a set of arbitrarily large measure. The endpoint distribution assigns exponentially small mass to such balls on that set. The same argument applies after any positive-measure restriction, by intersecting the restriction with the good set.

The past assertion follows in reversed time. Conditional Shannon–McMillan–Breiman gives nonatomicity of the opposite half-itinerary, and finite multiplicity passes this to the endpoint.

These estimates also justify the following convenient rule.

> A random variable of zero information dimension cannot recover one of these endpoints by a map which is smooth on countably many smooth rank charts, even on an event of positive probability.

Indeed, restrict to a positive-measure part of one chart on which the map is Lipschitz. Zero information dimension passes to positive-probability restrictions and to Lipschitz images.

---

## 5. A Lie-algebra replacement for the pole argument

There is a shorter route than the proposed minimal-circuit argument.

Let
\[
\mathfrak s(F)=
\{X\in\mathfrak{sl}_2^d:
d\pi(X)E(F)\subset E(F)\},
\tag{11}
\]
where \(\pi\) is the tensor representation.

This is the Lie algebra of the stabilizer of \(E(F)\).

By Section 3, its projection to the \(i\)-th factor contains the infinitesimal dilations of speed \(L_i\) fixing \(f_i\) and the various \(p_i\) in the conditional past support.

There are at least two distinct such past endpoints. In coordinates putting \(f_i=\infty\), the infinitesimal vector fields are multiples of
\[
(z-p_i)\frac{\partial}{\partial z}.
\]
Their difference is a nonzero translation. Thus the projected Lie algebra contains the two-dimensional Borel algebra fixing \(f_i\).

It is either that Borel algebra or all of \(\mathfrak{sl}_2\).

If it is the Borel algebra, its unique fixed point is \(f_i\). This recovers \(f_i\) from \(E(F)\).

The recovery is sufficiently regular for Lemma 2. In fact, (11) is a system of linear equations in \(X\) with coefficients obtained from \(E\). On rank charts, its kernel and projection are smooth functions of \(E\). The common fixed point of a Borel algebra can be obtained as the kernel line of its derived nilpotent algebra.

Lemmas 1 and 2 exclude this possibility.

We have proved
\[
\operatorname{pr}_i\mathfrak s(F)=\mathfrak{sl}_2
\quad\text{for all }i.
\tag{12}
\]

### 5.1. Subdirect products of simple Lie algebras

A Lie subalgebra of \(\mathfrak{sl}_2^d\) surjecting onto every factor is a direct sum of twisted diagonal copies of \(\mathfrak{sl}_2\).

For completeness, one proves this inductively. Project away the last factor. The kernel inside the last simple factor is an ideal, hence zero or the full factor. In the first case the last projection is a surjective homomorphism from the previously obtained direct sum to a simple algebra. It factors through exactly one simple summand, by an automorphism. In the second case one gains an independent summand.

It follows that there is a partition \(\mathcal P\) and projective maps \(M_i\), normalized by \(M_b=1\), such that
\[
\mathfrak s(F)=
\bigoplus_{B\in\mathcal P}
\left\{
(\operatorname{Ad}(M_i)X)_{i\in B}:
X\in\mathfrak{sl}_2
\right\}.
\tag{13}
\]

Every automorphism of the real algebra \(\mathfrak{sl}_2\) is induced by an element of \(\mathrm{PGL}_2(\mathbb R)\).

Apply (13) to the infinitesimal dilations of Section 3. Conjugacy of the generators preserves their speeds and their attracting and repelling eigenlines. Therefore
\[
L_i=L_b,\qquad
f_i=M_i f_b,\qquad
p_i=M_i p_b
\quad(i\in B)
\tag{14}
\]
for every conditional past in the support.

The maps preserve orientation because they agree with the orientation-preserving boundary conjugacies on at least three cyclically ordered points.

The partition is invariant under shift, and hence constant almost surely by ergodicity. The maps are determined by \(E\), are smooth on rank charts, and satisfy
\[
H_n(M_i)=o(n).
\tag{15}
\]
Their equivariance is
\[
M_i(Tx)=
\rho_i(a(x))^{-1}M_i(x)\rho_b(a(x)).
\tag{16}
\]

### 5.2. Independence of different blocks

We will also need the following consequence.

In charts sending \(f_b\) to infinity, there is no nontrivial affine relation among the past coordinates of distinct block representatives.

Indeed the connected stabilizer in (13) acts independently on the different blocks. Starting with any one Segre vector in \(E\), its orbit supplies the Segre vectors corresponding to arbitrary independent choices of the representative projective points, with the other coordinates determined by the \(M_i\).

An affine relation among the representative coordinates, after clearing denominators, is a multihomogeneous linear functional on the Segre space. If it vanishes on the actual conditional pasts it vanishes on \(E\), hence on this entire product orbit. Its coefficients must all vanish.

This proves the conclusion sought in the pole step without requiring the affine-circuit calculation.

The proposed circuit argument looks plausible, but this Lie-algebra argument also supplies the block structure and its natural equivariance directly.

---

## 6. The identifications are measurable from both ends

Fix one nontrivial identification \(M=M_i\) from a representative \(b\) to \(i\).

It is future measurable. I claim it is also past measurable.

Condition on the entire past and sample independently two possible values \(M,N\). Each marginal has zero information dimension, so their joint law does too, by entropy subadditivity.

Both maps take the actual past point \(p_b\) to \(p_i\). On the event \(M\ne N\), this means
\[
\det(Mv(p_b),Nv(p_b))=0.
\tag{17}
\]

The left side is a nonzero homogeneous quadratic in \(v(p_b)\). It has at most two projective roots.

The roots can be selected by countably many Lipschitz pieces. For distinct real roots use the ordinary smooth root charts away from the discriminant. At a double root use the rational double-root formula in an appropriate projective chart.

If \(M\ne N\) had positive probability, (17) would recover \(p_b\), up to a finite choice, from a zero-information-dimension pair. This contradicts Lemma 2.

The two independent conditional samples must agree almost surely. The conditional distribution of \(M\) given the past is a point mass.

Consequently
\[
\boxed{\quad
\mathcal L(f_b\mid M)\ \text{and}\
\mathcal L(p_b\mid M)
\text{ are both nonatomic.}
\quad}
\tag{18}
\]

For the forward endpoint use past measurability of \(M\) and nonatomicity of the forward endpoint conditioned on the past. For the backward endpoint use future measurability.

This two-sided property is important. Zero information dimension alone would not justify (18) for an arbitrary measurable map.

---

# 7. Atomicity by infinitesimal motions

This is the principal step.

The projective identifications obtained above could conceivably vary on a very thin Cantor set. Looking only at signed second variations is problematic because a mixed-sign quadratic form can be indefinite.

Instead, consider the distribution of directions from one identification to nearby identifications.

### Lemma 3 — Atomicity of a zero-dimensional equivariant identification

Suppose \(M:\Sigma\to G\) satisfies (15), (16), and (18), for a pair of hyperbolic holonomies. Then the distribution of \(M\) is purely atomic.

#### Proof

Let \(\nu=M_*\mu\).

The set of atoms of \(\nu\) is countable. Because the transition maps in (16) are invertible and there are only finitely many transition types, the property of being an atom is invariant almost surely. Ergodicity gives the dichotomy between purely atomic and nonatomic.

Assume for contradiction that \(\nu\) is nonatomic.

### 7.1. A small-annulus consequence of zero information dimension

View \(G\) as the open positive-determinant part of the projective space of \(2\times2\) matrices. Use a smooth projective metric on the compact ambient \(\mathbb{RP}^3\).

Set
\[
b_n=\int -\log\nu(B(m,e^{-n}))\,d\nu(m).
\]
A regular partition with cells of diameter at most \(e^{-n}\) gives
\[
0\le b_n\le H_{n+O(1)}(M)=o(n).
\tag{19}
\]

The sequence is nondecreasing. For each fixed integer \(k\),
\[
\frac1N\sum_{n=k+1}^N (b_{n+k}-b_{n-k})
\longrightarrow0.
\tag{20}
\]

Choose a common sequence \(n_j\to\infty\) by diagonal extraction such that, writing \(r_j=e^{-n_j}\),
\[
\int
\log\frac{\nu(B(m,Cr_j))}
         {\nu(B(m,r_j/C))}
\,d\nu(m)\longrightarrow0
\qquad\text{for every fixed }C>1.
\tag{21}
\]

In particular the normalized restrictions of \(\nu\) to the small and large balls in (21) differ by \(o(1)\) in mean total variation.

This holds at a common sequence of scales for all the finitely many transition maps.

### 7.2. Exact projective directions

For distinct projective matrices \(m,n\in G\) define
\[
D(m,n)=
\left[
m^{-1}n-\frac12\operatorname{tr}(m^{-1}n)I
\right]
\in\mathbb P(\mathfrak{sl}_2).
\tag{22}
\]
The formula is independent of scalar representatives. The projected traceless matrix is zero precisely when \(m=n\).

For a transition map
\[
A(m)=u^{-1}mv
\]
one has exactly
\[
D(A(m),A(n))
=\operatorname{Ad}(v^{-1})D(m,n).
\tag{23}
\]

Define a probability kernel
\[
\eta_j(m)=
D(m,\cdot)_*
\frac{\nu|_{B(m,r_j)}}{\nu(B(m,r_j))}.
\tag{24}
\]

There is no diagonal mass because \(\nu\) is nonatomic.

The spaces of directions are compact. Passing to a weak-* subsequence in the space of probability kernels over \(\nu\), obtain a kernel \(\eta(m)\).

Explicitly, convergence is tested against integrable functions of \(m\) and continuous functions of the direction.

### 7.3. Equivariance of the limiting kernel

This point needs care because the distribution of \(M\) conditioned on a transition need not be \(\nu\).

Fix a transition \(a\) of positive probability. Write \(\nu_a\) for the conditional law of the initial \(M\), and write
\[
\nu'_a=A_*\nu_a
\]
for the conditional law at the terminal point.

Both are absolutely continuous with respect to \(\nu\).

By differentiation of Radon–Nikodym densities, for \(\nu_a\)-almost every \(m\), normalized restrictions of \(\nu_a\) and \(\nu\) to \(B(m,r)\) become equal in total variation as \(r\to0\). Indeed, if \(w=d\nu_a/d\nu\), the relevant bound is the normalized mean oscillation of \(w\) about \(w(m)>0\).

The analogous statement holds for \(\nu'_a\) at the terminal point.

The maps \(A\) extend to projective linear automorphisms of the ambient projective matrix space. In particular they are bi-Lipschitz. Hence
\[
B(A(m),r/C)
\subset A(B(m,r))
\subset B(A(m),Cr).
\]
By (21), the normalized terminal restrictions on these different sets differ by a quantity tending to zero in probability and in mean, also for the absolutely continuous terminal law.

Combining the two differentiation statements, the ball comparison and (23), we obtain
\[
\int
\left\|
\eta_j(A(m))-
\operatorname{Ad}(v^{-1})_*\eta_j(m)
\right\|_{\rm TV}\,d\nu_a(m)
\longrightarrow0.
\tag{25}
\]

Pass to the weak-* limit. This is legitimate for bounded measurable tests of the base variable because the transition marginals are absolutely continuous and their densities are in \(L^1(\nu)\).

It follows that
\[
\eta(M(Tx))=
\operatorname{Ad}(\rho_b(a(x))^{-1})_*
\eta(M(x))
\quad\text{a.s.}
\tag{26}
\]

Thus the non-atomic law of identifications has produced an invariant probability distribution of infinitesimal projective motions.

### 7.4. The invariant direction distribution is impossible

Lift \(\mu\) to the skew product with \(\mathbb P(\mathfrak{sl}_2)\) using
\[
d\widehat\mu(x,[X])=d\mu(x)\,d\eta(M(x))([X]).
\]
By (26), this is an invariant probability.

In the endpoint coordinates of Section 3, the adjoint cocycle has three one-dimensional subspaces, with distinct Lyapunov exponents
\[
-L_b,\quad0,\quad L_b.
\]

The corresponding projective vector fields are represented by
\[
\frac{\partial}{\partial z},
\qquad z\frac{\partial}{\partial z},
\qquad z^2\frac{\partial}{\partial z}.
\]

An invariant projective probability is supported on the union of these three lines. One elementary proof is to take ratios of any two nonzero moving-frame coordinates of \(X\). Their logarithms have nonzero linear drift by (8), whereas their distribution is stationary. Both coordinates cannot be nonzero on a positive-measure invariant event.

Returning to the original coordinates, each of these three lines determines at least one of the endpoints \(f_b(x),p_b(x)\). The two nilpotent lines have their respective unique fixed points, and the semisimple line has exactly those two fixed points.

Thus for \(\widehat\mu\)-almost every \((x,[X])\), at least one of \(f_b(x),p_b(x)\) is a zero of the infinitesimal projective vector field \(X\).

But conditional on \(M\), the direction \(X\) was sampled independently of the trajectory. For each nonzero \(X\), its zero set on \(\mathbb{RP}^1\) has at most two points. Both endpoint laws conditioned on \(M\) are nonatomic by (18).

The probability of this event is zero, a contradiction. ∎

---

### Why this handles mixed signs

The Lie group action has forced an infinitesimal motion to be of one of three special geometric types, each detecting an actual endpoint.

The small-annulus argument forces the distribution of those motions to depend only on the identification.

Positive entropy prevents any such distribution from detecting those endpoints.

There is no definiteness assumption on a signed quadratic form anywhere in this argument. In particular it covers cases where every low-order signed moment that one might try to use in a perturbative proof cancels.

Applying Lemma 3 to each nontrivial \(M_i\), the joint tuple \(M\) is countably valued. Ergodicity and equivariance imply that it belongs almost surely to a single countable \(\Gamma\)-orbit.

---

## 8. Balance of every block

Atomicity makes the last step of the proposed general theorem particularly short.

Let
\[
c_B=\sum_{i\in B}h_i.
\]
Suppose some \(c_B\ne0\).

Choose an atom \(M^0\) of the joint identification tuple with positive probability. Restrict the future distribution to this atom. Further restrict to a positive-measure compact Lusin set on which the conditional past law varies weakly continuously and all the relevant endpoint charts are regular.

Choose a future \(F\) in the support of this restricted law and distinct futures \(F_n\to F\) there.

Write \(f_b,g_{b,n}\) for their representative forward endpoints. In each block the projective identifications are exactly the same for the two futures.

Choose conditional pasts \(p,q\) over \(F\), and choose pasts \(q_n\) over \(F_n\) converging to \(q\). The inequality (5), together with exact projective invariance of cross-ratios within the blocks, becomes
\[
\sum_B c_B
\log\left|
\frac{(f_b-q_{b,n})(g_{b,n}-p_b)}
     {(f_b-p_b)(g_{b,n}-q_{b,n})}
\right|\ge0.
\tag{27}
\]

Let
\[
\delta_{B,n}=g_{b,n}-f_b,\qquad
D_n=\max_{c_B\ne0}|\delta_{B,n}|.
\]
After passing to a subsequence,
\[
\frac{\delta_{B,n}}{D_n}\longrightarrow u_B
\quad(c_B\ne0)
\]
with at least one \(|u_B|=1\).

Divide (27) by \(D_n\) and expand the logarithm. Because the expression vanishes identically at \(g=f\) for every allowed \(q_n\), convergence of \(q_n\) without any prescribed rate is enough. We obtain
\[
\sum_B c_Bu_B
\left(
\frac1{f_b-p_b}-\frac1{f_b-q_b}
\right)\ge0.
\tag{28}
\]

Interchanging the limiting pasts gives the opposite inequality, so equality holds.

Therefore
\[
\sum_B c_Bu_B\frac1{f_b-p_b}
\]
is constant throughout the conditional past support.

This is a nontrivial affine relation among distinct block representatives in charts with pole \(f_b\). It contradicts Section 5.2.

Hence
\[
\boxed{\qquad \sum_{i\in B}h_i=0
\quad\text{for every block }B.\qquad}
\tag{29}
\]

Since the \(L_i\) agree within each block, this proves the proposed average-length theorem, with a stronger partition than the one obtained by merely grouping equal numerical averages.

In particular,
\[
\sum_i h_i=0.
\tag{30}
\]

---

# 9. From atomic identifications to actual subgroups

Fix one atom \(M^0\). Its stabilizer for the action
\[
\gamma\cdot(M_i)_i
=
(\rho_i(\gamma)M_i\rho_b(\gamma)^{-1})_i
\]
is exactly \(K=K(\mathcal P,M^0)\) in (1).

The orbit of \(M^0\) identifies with \(\Gamma/K\).

The equivariant label \(M(x)\) therefore supplies an equivariant coset choice for the lifted geodesic coding. More explicitly, choose \(\gamma(x)\) with
\[
M(x)=\gamma(x)\cdot M^0.
\]
Then
\[
\gamma(Tx)\in a(x)^{-1}\gamma(x)K.
\]

If \(\widetilde v(x)\) is the chosen lifted reference section point, map it to
\[
K\gamma(x)^{-1}\widetilde v(x)
\]
in the unit tangent bundle of the cover \(K\backslash\mathbb H^2\).

The preceding equivariance is exactly the compatibility needed at the suspension identifications. Pushing forward the symbolic suspension measure gives a finite invariant lift of the original measure to that cover.

An elementary subgroup cannot support an invariant probability projecting to positive entropy. Its recurrent geodesics consist at most of a closed axis, since the ambient group has no parabolics.

Thus \(K\) is nonelementary.

### Converse

Suppose an invariant probability admits a finite invariant lift to a balanced common-holonomy cover.

Take a recurrent typical lifted orbit. Long near-returns in the cover are closed by elements of \(K\). All these periodic orbits satisfy
\[
H(\gamma)=
\sum_B\left(\sum_{i\in B}h_i\right)\ell_b(\gamma)=0.
\]
Closing errors for the projected Hölder length cocycles are bounded and tend to zero for sufficiently close returns. Dividing by the lengths of the orbit segments and applying Birkhoff gives contact.

This proves the measure-level assertion of Theorem A.

There is also a useful support formulation. For any such subgroup \(K\), let
\[
\Omega_K=
\overline{\bigcup_{\gamma\in K\setminus\{1\}}
\text{projected closed geodesic of }\gamma}.
\]
Every invariant measure supported on \(\Omega_K\) is a contact. One can see this by a nonnegative Livšic representative of the nonnegative-period Hölder cocycle. It vanishes on every one of the indicated periodic orbits, hence on their closure.

### Existence and finite covers

Every nonelementary subgroup of a closed surface group contains a convex-cocompact free rank-two subgroup, for example by taking suitable powers of two elements with disjoint fixed point sets.

The trapped geodesic flow of this subgroup has a compact hyperbolic basic set and positive entropy. Its projection to the original surface is finite-to-one on that compact set and preserves positive entropy. This proves the existence implication in the reverse direction.

For the virtual subsurface statement, take the compact convex core of the rank-two subgroup. By Scott's subgroup separability theorem it embeds in a finite cover. Apply this to the finitely many marked metrics and pass to a common finite cover if necessary. Conjugacy of the restricted holonomies is exactly marked isometry of the corresponding convex cores within each block.

This completes Theorem A.

---

## 10. Consequences for the Lie group and the length cone

### 10.1. Zariski closure

For a positive-entropy contact, the common subgroup can be chosen so that its Zariski closure in \(G^d\) is precisely
\[
\prod_{B\in\mathcal P}
\operatorname{Diag}_{M,B}(G).
\tag{31}
\]

Indeed, each projection of a nonelementary Fuchsian group is Zariski dense in \(G\). The subdirect-product argument used in Section 5 applies again to its Zariski closure.

A further diagonal linkage between two previously distinct blocks would give an additional projective identification on the subgroup's limit set. Almost every lifted recurrent line has both endpoints in this limit set. The additional identification would therefore give a multiaffine relation on the conditional past support, contradicting the independence of the previous blocks.

Thus the Lie algebra recovered from the measurable conditional geometry is also realized by an actual subgroup of the surface group.

For comparison, the Zariski closure of the entire \(\Gamma\) in \(G^d\) is the full product for pairwise distinct marked metrics. A diagonal linkage for the entire group would contradict marked-length-spectrum rigidity.

Positive-entropy boundary measures therefore come from a genuine drop of algebraic hull.

### 10.2. Characterizing subgroup length relations directly

There is a useful independent fact. For a nonelementary subgroup \(K<\Gamma\), all linear relations among the restrictions
\[
\ell_1|_K,\ldots,\ell_d|_K
\]
are generated by differences of lengths of conjugate restricted representations.

Here is a rank-one proof.

Pass to the distinct diagonal factors of the Zariski closure of \(K\), and suppose
\[
\sum_{j=1}^m c_j\ell_j(\gamma)=0
\qquad(\gamma\in K).
\]

Choose \(A\in K\) with pairwise distinct positive lengths in the distinct factors. This is possible by Zariski density, since equality of squared traces is a proper algebraic equation for two independent factors.

In eigenbases for \(A\), choose \(B\in K\) with matrices
\[
B_j=\begin{pmatrix}a_j&b_j\\c'_j&d_j\end{pmatrix}
\]
satisfying \(a_jb_jc'_j\ne0\) for every \(j\), again by Zariski density.

The trace formula gives
\[
\ell_j(A^nB)
=
n\ell_j(A)+2\log|a_j|
+
2\frac{b_jc'_j}{a_j^2}e^{-n\ell_j(A)}
+
O(e^{-2n\ell_j(A)}).
\tag{32}
\]

Subtract the linear term in the purported relation and pass to the limit to remove the constant term. Among the indices with \(c_j\ne0\), select the one with smallest \(\ell_j(A)\). Dividing by its exponential gives a nonzero limit, a contradiction.

Thus all \(c_j=0\).

In particular, the balanced block condition is precisely the vanishing condition of the linear length functional on the subgroup's algebraic hull.

### 10.3. Generic absence of positive entropy

There are only countably many finitely generated subgroups of \(\Gamma\).

For a fixed nontrivial \(\gamma\) and pair \(i\ne j\), the equation
\[
\ell_i(\gamma)=\ell_j(\gamma)
\]
defines a proper real-analytic locus in the product of Teichmüller spaces.

A positive-entropy boundary contact requires at least one such equality, and in fact requires the much stronger simultaneous equality on a nonelementary subgroup.

It follows that, outside a countable union of proper real-analytic loci, **every nonzero supporting functional has only zero-entropy contacts**.

This is both a Baire-generic and a Lebesgue-almost-everywhere conclusion.

### 10.4. An entropy formula

Fix a reference metric \(X\). For a subgroup \(K\) let \(\delta_X(K)\) be its critical exponent.

Let \(\mathscr K_H\) consist of the nonelementary groups of the form (1) arising from balanced partitions. Then the supremum of the entropies of ergodic contact probabilities is
\[
\boxed{\quad
\sup_{K\in\mathscr K_H}\delta_X(K),
\quad}
\tag{33}
\]
with the empty supremum interpreted as zero.

For the upper bound, use the finite invariant lift. Return words to a fixed section and a fixed coset give elements of \(K\). For an ergodic entropy-\(h\) measure, Shannon–McMillan–Breiman and Birkhoff give exponentially many typical return words with displacement at most \((1+\varepsilon)t\), at exponential rate at least \(h-\varepsilon\) per unit reference time. In a finite Markov coding the multiplicity of words for one element is at most subexponential. One can close at the same rectangle and use the finite multiplicity of the periodic coding. Thus \(h\leq\delta_X(K)\).

For the lower bound one can use the approximation of a Fuchsian group's critical exponent by those of its finitely generated convex-cocompact subgroups. In this setting there is also an elementary orbit-packing argument. Choose exponentially many elements of a large displacement shell, pass to a family with separated attracting and repelling boundary sectors, and then choose a uniformly separated family of image intervals at scale \(e^{-t}\). These give a free semigroup by ping-pong, with generator displacement \(t+O(1)\) and exponential growth rate arbitrarily close to \(\delta_X(K)\). The finitely generated group containing it is convex cocompact and still satisfies the common-holonomy relations. Its Bowen–Margulis measure gives the required contacts.

One can take a maximum whenever the supremum is positive. The compact set of contact probabilities in the base flow has an entropy maximizer by upper semicontinuity, and some ergodic component maximizes entropy. Theorem A then supplies a group attaining (33).

For distinct metrics and a proper supporting plane this maximum is strictly less than \(1\). Otherwise the unique entropy-one reference-flow measure would be a contact. It has full support, which, by the nonnegative Livšic argument, would make every periodic orbit a contact. Equation (32) and the full product Zariski closure exclude a nonzero such linear relation.

---

# 11. One negative coefficient and crossing rigidity

Suppose now that there is just one negative coefficient.

By (29) there can be only one block. Normalize the coefficients so that
\[
H=\sum_{i=1}^m p_i\ell_i-\ell_0,
\qquad p_i>0,\quad\sum_i p_i=1.
\tag{34}
\]

Take two crossing limiting contact lines. In factor \(i\) let \(\theta_i\) be their corresponding oriented crossing angle and put
\[
t_i=\sin^2(\theta_i/2)\in(0,1).
\]

The two orientations of the second line in (5) give, possibly interchanging the two functions,
\[
\sum_i p_i\log t_i\geq\log t_0,\qquad
\sum_i p_i\log(1-t_i)\geq\log(1-t_0).
\tag{35}
\]

By weighted arithmetic-geometric mean,
\[
\sum_i p_i t_i\geq t_0,\qquad
\sum_i p_i(1-t_i)\geq1-t_0.
\]

Their sum is equality, so both are equalities. Strictness in the arithmetic-geometric mean implies
\[
t_i=t_0\qquad\text{for every }i.
\tag{36}
\]

Thus the four endpoints of any two crossing limiting contact lines have exactly the same cross-ratio in every active metric.

### 11.1. A useful closure under taking chords

There is an additional consequence of equality in (35).

If two limiting contact lines cross, **every chord between their four endpoints is again a limiting contact line**.

Indeed, take the products of the approximating sequences \(A_n,B_n\) from (4), using either orientation for each. Their normalized rank-one limits have the attracting endpoint of the first factor and the repelling endpoint of the second. Equality in (5) says precisely that \(H(A_n^{\pm1}B_n^{\pm1})\to0\).

All the desired chords result.

This supplies a purely geometric propagation argument. If a set \(U\) of endpoints has all its chords in the limiting contact set, and a new contact chord \((a,b)\) crosses a chord \((u,v)\) of \(U\), then all the chords of \(U\cup\{a,b\}\) are in the contact set.

For each \(x\in U\), choose one of \(u,v\) on the opposite side of \((a,b)\) from \(x\). Apply the four-endpoint result to that chord and \((a,b)\).

By induction and closure, on such a complete set of endpoints all cross-ratios agree in every metric. They are therefore identified by one common tuple of projective maps.

This is stronger than a second-order argument in the one-negative case.

### 11.2. Disjointness of common cores

Consider any two nonelementary common-holonomy groups, with identification tuples \(M,N\).

Their axis sets are dense in the pairs of distinct points of their respective limit sets. All these axes are limiting contact lines, by taking powers.

If the interiors of their convex hulls intersect, there are crossing chords from the two limit sets, unless their ideal endpoint sets already coincide in at least three points. In the latter case the projective maps agree immediately.

In the crossing case, the chord-propagation argument shows that \(M\) and \(N\) agree on a common set of at least three projective points, hence agree everywhere.

It follows that distinct maximal identification tuples have disjoint hull interiors.

In particular, for a maximal common equalizer \(K\) and \(\gamma\notin K\),
\[
\operatorname{int}\operatorname{Hull}\Lambda K
\ \cap\
\operatorname{int}\bigl(\gamma\operatorname{Hull}\Lambda K\bigr)
=\varnothing.
\tag{37}
\]

The convex core therefore embeds on its interior into the original surface. It has finite area. A finite-area convex hyperbolic surface of this type with no ambient parabolics is a compact finite-type convex core. For instance, double along the geodesic boundary to obtain the finite-area conclusion on topology, and then use the absence of parabolics in \(K\).

Each such nonelementary core has area at least \(2\pi\). Their interiors are disjoint in the closed base surface, so there are only finitely many of them.

This proves Theorem B.

### 11.3. A little more about zero-entropy contacts

The same crossing argument gives a refinement for the whole contact locus under (34).

Take recurrent contact lines that cross one another. The complete chord set generated by the pair has a common identification tuple. Return elements for either line sufficiently close to that line preserve the identification tuple, since the returned line still crosses a fixed chord of the set and the propagation argument applies again.

The endpoints of the recurrent lines therefore belong to the limit set of its stabilizer. Two crossing lines make that stabilizer nonelementary.

Consequently, outside the common cores, recurrent contact lines cannot cross one another, even after deck translation. Their closure there is laminar. A contact current decomposes into parts carried by the common cores and a measured-lamination remainder, allowing boundary leaves to be assigned to either part.

This does not assert that every measured lamination in the complementary region is a contact. It must still satisfy the length equality.

---

## 12. Why a triple has only the diagonal possibility

There is a standard strict average-stretch inequality for distinct marked hyperbolic metrics of the same closed surface,
\[
i(L_X,L_Y)>i(L_X,L_X)
\qquad (X\ne Y),
\tag{38}
\]
where \(L_X\) denotes the Liouville current.

One way to prove it is to apply the entropy inequality to the Morse time change from the \(X\)-flow to the \(Y\)-flow and the entropy-one Liouville probability of \(X\). Equality would make the time-changed measure the entropy maximizer for \(Y\). Equality of the corresponding Gibbs states gives a Livšic cohomology of the normalized length cocycles, hence equality of all marked lengths and marked-length-spectrum rigidity.

It follows that a balanced nonnegative functional cannot have just one positive coefficient and otherwise negative coefficients. Evaluate on the Liouville current of the positive metric and use (38).

For a triple with a positive-entropy contact, (29) forces the following.

* A two-active balanced functional is impossible by (38), equivalently by the usual rigidity for domination between two hyperbolic metrics.
* With three active coefficients there is a single block.
* There must be two positive coefficients and one negative coefficient.

Theorem B applies.

Thus the diagonal statement is accompanied by a geometric classification of the positive-entropy carriers.

---

# 13. A mixed-sign counterexample to embedded subsurface rigidity

I now construct the examples of Theorem C.

The guiding idea is to preserve a free subgroup exactly while varying the relative position of two portions of its immersed core. The signed length inequality comes from strict concavity of the logarithmic transition factors of long Schottky generators.

The global closed-surface inequality then comes from twisting the positive metrics along the doubling seams.

Let
\[
H=\sum_{\alpha=1}^{p}P_\alpha\ell_\alpha^+
-\sum_{\beta=1}^{q}Q_\beta\ell_\beta^-,
\]
where \(p,q\ge2\),
\[
P_\alpha,Q_\beta>0,\qquad
\sum P_\alpha=\sum Q_\beta=1.
\tag{39}
\]

Choose distinct sufficiently small real numbers \(t_\beta\) with
\[
\sum_\beta Q_\beta t_\beta=0
\]
and distinct \(u_\alpha\) with
\[
\sum_\alpha P_\alpha u_\alpha=0.
\]

### 13.1. The bordered surface

Use the disk model. Choose three oriented hyperbolic axes \(A,B,C\), with endpoints in cyclic order
\[
A,\ B,\ a,\ b,\ C,\ c,
\tag{40}
\]
where lowercase denotes the inverse letter's attracting endpoint.

Choose the first two axes through the disk center. Their intersection angle can be any fixed nonright angle bounded away from \(0,\pi\). Choose the two endpoints of \(C\) in the indicated remaining arc.

Give the three transformations equal large translation length \(2\log L\). For \(L\) sufficiently large these form a classical Schottky group of rank three. One sees this by taking the perpendicular paired sides far out along the six directions. The corresponding outer halfplanes are pairwise disjoint.

The convex core \(Y_0\) has the topology of the thickening of the three-loop bouquet with cyclic order (40). The peripheral cyclic words are, up to orientation and cyclic permutation,
\[
AbaBC,\qquad c.
\tag{41}
\]
Indeed they are the cycles of cyclic succession composed with letter inversion. The surface has genus one and two boundary components.

Let \(D_t\) be the elliptic rotation about the disk center, parametrized so that its action on real vector lines is rotation by \(t\). Deform the generators by
\[
A_t=A,\qquad
B_t=D_tBD_t^{-1},\qquad
C_t=CD_t^{-1}.
\tag{42}
\]

For all the chosen small parameters these are Schottky representations with the same marking. Denote their convex cores by \(Y_t\).

The crucial identity is
\[
C_tB_tC_t^{-1}=CBC^{-1}.
\]
Thus the marked holonomy on
\[
K=\langle A,CBC^{-1}\rangle
\tag{43}
\]
is exactly independent of \(t\).

On the other hand, the intersection angle of the marked axes \(A,B\) changes with \(t\).

### 13.2. The switch inequality

Assign the six letters the labels
\[
e(A)=e(a)=e(C)=0,\qquad
e(B)=e(b)=e(c)=1.
\]

Writing \(G_s\) for the original matrix of a letter \(s\), (42) becomes
\[
G_s(t)=D_{e(s)t}\,G_s\,D_{-e(s^{-1})t}.
\tag{44}
\]

In a cyclically reduced word, a turn \(s,r\) contributes an inserted rotation exactly when
\[
e(s^{-1})\ne e(r).
\]
Call it a switch and denote the number of switches by \(m(w)\).

I claim that, for sufficiently large \(L\), uniformly over all cyclically reduced words,
\[
\ell_0(w)-\sum_\beta Q_\beta\ell_{t_\beta}(w)
\ge c\,m(w)
\tag{45}
\]
for some \(c>0\).

Here is the uniform estimate establishing this claim.

Write the spectral decomposition
\[
G_s=L\,v_sw_s^{\mathsf T}
+L^{-1}(I-v_sw_s^{\mathsf T}),
\qquad
w_s^{\mathsf T}v_s=1,
\quad \ker w_s^{\mathsf T}=\mathbb R v_{s^{-1}}.
\tag{46}
\]

The vectors and covectors are chosen from a fixed finite set, independent of \(L\). For all reduced adjacent letters and all allowed inserted rotations \(R\),
\[
|w_s^{\mathsf T}Rv_r|\ge c_0>0.
\tag{47}
\]

Cut a cyclic product at one insertion between \(s\) and \(r\), and denote by \(Q\) the remaining product starting at \(G_r\) and ending at \(G_s\).

Uniformly in the other inserted rotations and the word length \(n\),
\[
Q=\lambda\left(v_rw_s^{\mathsf T}+O(L^{-2})\right),
\qquad |\lambda|\ge(c_1L)^n.
\tag{48}
\]
For clarity, the estimate follows by applying (46) inductively to vectors in small projective neighborhoods of the \(v_s\). Equation (47) gives expansion at least \(c_1L\) and projective error \(O(L^{-2})\) at every step. Apply the same argument to the transposed product to obtain its other direction. In dimension two the determinant-one condition bounds the remaining rank-one error. Equivalently, use \(Qv_s\) and \(w_r^{\mathsf T}Q\) to recover the leading rank-one part, with the remaining matrix entry bounded by the reciprocal of their large common matrix coefficient.

The trace formula and (48) show that replacing just this insertion from \(I\) to \(R\) changes length by
\[
2\log\left|
\frac{w_s^{\mathsf T}Rv_r}{w_s^{\mathsf T}v_r}
\right|+O(L^{-2}),
\tag{49}
\]
with the error uniform in all other insertions.

Telescope over exactly the switches. Every leading term in (49), as a function of \(t\), is twice a difference of values of
\[
\log|\sin(\theta\pm t)|.
\]
There are only finitely many possible turns, and all relevant angles stay away from zeros of the sine. We have
\[
\frac{d^2}{dt^2}\log|\sin(\theta\pm t)|
=-\frac1{\sin^2(\theta\pm t)}<0.
\]

Strict concavity and the weighted mean-zero condition on the \(t_\beta\) give a uniformly positive gap for every switch. The total error is \(O(L^{-2}m(w))\), rather than \(O(L^{-2}|w|)\), because (49) was applied only to changed insertions.

Increasing \(L\) proves (45).

Both peripheral words in (41) have switches. In particular their lengths satisfy the strict inequalities
\[
b_0>\sum_\beta Q_\beta b_{t_\beta}
\tag{50}
\]
for each marked boundary component.

The strict boundary inequality is what will allow the closed-surface construction.

### 13.3. Doubling and twisting

Double each \(Y_t\) along its two geodesic boundary components using the marked zero-twist gluing. The resulting closed surface has genus three.

Take as the negative metrics these doubles of \(Y_{t_\beta}\).

For the positive metrics take doubles of \(Y_0\), introducing twist \(Tu_\alpha\) in boundary circuits along each doubling seam. Here \(T>0\) is a large common parameter to be chosen.

All the positive metrics have the same restricted marked holonomy on either open half. The negative metrics share the same marked restriction on (43) with the positive ones.

We must prove the inequality for curves crossing the seams, including curves winding arbitrarily many times around them.

### 13.4. A uniform seam estimate

Consider a closed curve crossing the seam system \(N>0\) times in its geodesic representative.

Its itinerary through the lifts of the seam system is determined topologically. In each intervening half-surface, consider the common perpendicular between the two consecutive seam lifts. Write \(d_j\) for its length.

At the \(j\)-th seam let \(s_j\) be the signed mismatch between the two adjacent perpendicular feet in normalized boundary circuits, using the chosen gluing. Let \(b_j\) be the length of that boundary.

The uniform length formula is
\[
\ell(\gamma)
=
\sum_{j=1}^N d_j+\sum_{j=1}^N b_j|s_j|+O(N).
\tag{51}
\]

The error is uniform in the individual perpendicular lengths and the winding numbers.

To verify it, for two distinct lifted boundary geodesics at distance \(d\), let \(x,y\) be the signed offsets of two points from the perpendicular feet. The hyperbolic cosine law gives
\[
\cosh D=\cosh d\,\cosh x\cosh y
\ \pm\ \sinh x\sinh y.
\]
Distinct boundary lifts in any one of the finitely many fixed half-metrics have a uniform positive distance bound by collars. Hence
\[
D\ge d+|x|+|y|-C.
\tag{52}
\]
The reverse inequality with \(C=0\) follows by taking the broken path through the feet.

Sum (52) over the arcs. At each seam the two offsets have absolute values summing to at least the mismatch. For the upper bound use the perpendicular arcs and join their endpoints along the seams. This proves (51).

Two further comparisons are needed.

**First**, the corresponding perpendicular lengths satisfy
\[
d_{0,j}-\sum_\beta Q_\beta d_{t_\beta,j}\ge-C.
\tag{53}
\]

Indeed, take the two conjugate peripheral elements stabilizing the indicated seam lifts. The product of suitable orientations of these primitives is an element of the half-surface group whose length is
\[
2d_j+O(1).
\]
This follows directly from the product trace formula for two ultraparallel axes. The primitive translation lengths are among a fixed finite list of boundary lengths. The estimate is therefore uniform for all such pairs of lifts.

Apply (45) to that same marked product in the different half-metrics to obtain (53).

**Second**, the normalized mismatches under the different zero-twist half-metrics differ by bounded amounts:
\[
s_{t_\beta,j}=s_{0,j}+O(1).
\tag{54}
\]

For an explicit proof, normalize the lifted seam to the vertical axis in the upper half-plane, with peripheral transformation \(z\mapsto e^bz\). Its normalized coordinate is \(\log y/b\). The perpendicular foot from a line with endpoints \(u,v\) on the same side has normalized coordinate
\[
\frac{\log|u|+\log|v|}{2b}.
\]
The boundary conjugacy between the two marked metrics, expressed in normalized logarithmic coordinates, commutes with translation by \(1\). Its displacement is bounded by periodicity. This bounds the change of each foot coordinate by a uniform constant. Equivariance reduces the estimate to finitely many representative seams.

For the positive metrics the effect of twisting is exact:
\[
s_{\alpha,j}^+=s_{0,j}+\sigma_jTu_\alpha,\qquad
\sigma_j\in\{1,-1\}.
\tag{55}
\]

### 13.5. Global positivity

Combine (51)–(55). With \(b_{0,j}\) the central boundary length and
\[
\bar b_j=\sum_\beta Q_\beta b_{t_\beta,j}<b_{0,j},
\]
we obtain
\[
H(\gamma)\ge
\sum_{j=1}^N
\left[
b_{0,j}\sum_\alpha P_\alpha
|s_{0,j}+\sigma_jTu_\alpha|
-\bar b_j|s_{0,j}|-C
\right].
\tag{56}
\]

For each boundary type the function
\[
\Phi(x)=b_0\sum_\alpha P_\alpha|x+u_\alpha|-\bar b|x|
\]
is strictly positive with a positive global minimum.

In fact Jensen gives
\[
\Phi(x)\ge(b_0-\bar b)|x|
\]
for \(x\ne0\), and at zero
\[
\Phi(0)=b_0\sum_\alpha P_\alpha|u_\alpha|>0.
\]
It is continuous and tends to infinity as \(|x|\to\infty\).

Scaling \(x=s_{0,j}/T\), and allowing either sign in (55), proves the existence of \(\kappa>0\) with
\[
H(\gamma)\ge(\kappa T-C)N.
\tag{57}
\]

Choose \(T>C/\kappa\).

Every curve crossing the seams then has strictly positive \(H\). Curves in a half-surface satisfy (45), and the seams themselves satisfy (50). Density of weighted closed curves in geodesic currents extends the inequality to all currents.

This proves the global supporting inequality.

### 13.6. The positive-entropy contact and failure of embeddedness

All the restrictions to \(K\) in (43) agree exactly, so \(H\) vanishes there.

The group \(K\) is a convex-cocompact free group of rank two. Project its Bowen–Margulis measure to the closed surface. It has positive entropy and is a contact. Its support contains the closed geodesics of \(A\) and of \(CBC^{-1}\), the latter projecting to \(B\).

The axes of \(A\) and \(B\) cross. The axis of \(A\) belongs to the hull of \(K\), while the axis of \(B\) belongs to the hull of \(C^{-1}KC\).

Their hull interiors intersect. Yet the identification of the two metrics on these two groups cannot be the same, because the marked angle of \(A,B\) varies under (42).

In particular, no common embedded marked-isometric subsurface can contain the support of the projected measure. Any such subsurface would contain the two crossing marked geodesics and preserve their marked intersection angle.

The positive metrics are mutually distinct by their twists. The negative metrics are mutually distinct by the varying marked angle, and the positive and negative metrics differ already on their half-surface restrictions, choosing all negative parameters nonzero. This last choice is possible for every \(q\ge2\).

This proves Theorem C.

### 13.7. The entire contact face of the example

There is a little more information available in this construction.

The switch-free reduced paths are exactly those read in the two-vertex graph with an \(A\)-loop at one vertex, a \(B\)-loop at the other, and a connecting edge \(C\). Its fundamental group, based at the first vertex, is exactly
\[
\langle A,CBC^{-1}\rangle.
\]

Inequality (45) bounds the length defect below by a positive constant times the total switch count. On the reduced-word coding of the convex-cocompact half-surface, switch count is a cylinder function. Periodic approximation extends the bound to all invariant measures in that half-surface.

Meanwhile (57) bounds \(H\) below by a positive multiple of intersection with the seam multicurve.

A contact current consequently has no transverse seam intersection. Its recurrent part lies in the two halves or on the seams. Seam mass is excluded by (50). Within either half the switch-cylinder measure must vanish.

It follows that the full contact face consists of currents carried by the two projected switch-free subgroup systems.

This supplies an example where the nonembedded subgroup geometry describes the exposed face itself, rather than just an isolated positive-entropy measure.

---

## 14. Realizability of every remaining sign pattern

There is also a simple complementary construction in the one-negative case.

Take a simple closed geodesic \(c\), a hyperbolic metric \(X_0\), and a Fenchel–Nielsen twist family \(X_t\) along \(c\). Choose distinct \(t_\alpha\) with
\[
\sum_\alpha P_\alpha t_\alpha=0.
\]
Convexity of geodesic length along the twist family gives
\[
\sum_\alpha P_\alpha\ell_{X_{t_\alpha}}-\ell_{X_0}\ge0.
\]

The holonomies on each component cut along \(c\) are unchanged up to conjugacy. A component of negative Euler characteristic supplies positive-entropy contacts.

Together with (38) and the mixed construction, this gives the following sign-pattern conclusion for existence of examples.

| Coefficient pattern | Positive-entropy contact possible for distinct marked metrics? |
|---|---|
| \(\sum h_i\ne0\) | No |
| Balanced, one positive coefficient | No |
| Balanced, one negative and at least two positive | Yes, with common subsurfaces |
| Balanced, at least two of each sign | Yes, including intersecting translates of common cores |

For a fixed tuple, the actual existence criterion is the simultaneous equalizer condition of Theorem A.

---

## 15. Qualifications and references

There are several distinctions worth preserving in the statement.

* **Finite generation.** The general argument gives a maximal simultaneous equalizer and a finite invariant lift. It does not require that every maximal equalizer be finitely generated. A finitely generated nonelementary subgroup always suffices for existence. In the one-negative case, embeddedness and area give finite generation of the maximal groups.
* **Zero entropy.** The general classification here concerns positive-entropy ergodic contacts. It does not classify every zero-entropy contact for arbitrary mixed signs.
* **Multiple blocks.** With several balanced blocks there need not be one isometric geometry shared across all active metrics. The conclusion is simultaneous subgroup conjugacy separately in each block.
* **Finite covers.** A common immersed core can always be replaced by an embedded one for an appropriate finitely generated subgroup in a finite cover. The mixed-sign example shows why that qualification cannot generally be removed.
* **Research status.** I have given the proposed proof and construction independently from the mathematical context supplied in the question. I have not checked the two recent preprints for overlapping results or priority, and would regard the atomicity lemma and the uniform Schottky example as the principal parts to subject to further independent mathematical review.

### Standard results used

1. R. Bowen, *Symbolic dynamics for hyperbolic flows*, American Journal of Mathematics **95** (1973), 429–460. Markov coding and periodic approximation for hyperbolic flows.

2. M. Ratner, *Markov partitions for Anosov flows on \(n\)-dimensional manifolds*, Israel Journal of Mathematics **15** (1973), 92–114.

3. G. Atkinson, *Recurrence of co-cycles and random walks*, Journal of the London Mathematical Society **13** (1976), 486–488. The zero-mean recurrent cocycle used in Section 2.

4. F. Bonahon, *The geometry of Teichmüller space via geodesic currents*, Inventiones Mathematicae **92** (1988), 139–162. The current interpretation of lengths and density of closed-curve currents.

5. R. Bowen and D. Ruelle, *The ergodic theory of Axiom A flows*, Inventiones Mathematicae **29** (1975), 181–202. Entropy, equilibrium states and the thermodynamic formalism used in the stretch argument.

6. A. N. Livšic, *Cohomology of dynamical systems*, Mathematics of the USSR-Izvestiya **6** (1972), 1278–1301. The periodic-data cohomology theorem. For the nonnegative representative one can also use the symbolic Mañé-subaction argument for Hölder functions.

7. J.-P. Otal, *Le spectre marqué des longueurs des surfaces à courbure négative*, Annals of Mathematics **131** (1990), 151–162. Marked-length-spectrum rigidity.

8. P. Scott, *Subgroups of surface groups are almost geometric*, Journal of the London Mathematical Society **17** (1978), 555–565, with the subsequent correction. The finite-cover embedding assertion.

9. S. P. Kerckhoff, *The Nielsen realization problem*, Annals of Mathematics **117** (1983), 235–265. Convexity of geodesic length along earthquakes.

10. C. J. Bishop and P. W. Jones, *Hausdorff dimension and Kleinian groups*, Acta Mathematica **179** (1997), 1–39. Critical exponents and approximation by geometric subgroups, relevant to the entropy interpretation.

The motivating works are Danciger–Guéritaud–Kassel, arXiv:2512.04684, and Canary–Kim, arXiv:2609.10325, as identified in the question.

---

## Conclusion

The proposed Segre-space method can be strengthened in two places.

First, the Lie algebra of the conditional Segre-space stabilizer recovers the diagonal blocks directly. Second, the zero information dimension of their projective identifications makes a nonatomic distribution incompatible with the adjoint dynamics of a positive-entropy geodesic measure.

The resulting classification has a concrete geometric form:
\[
\boxed{
\begin{gathered}
\text{positive-entropy contact}\\
\Updownarrow\\
\text{finite invariant lift to a balanced common-holonomy cover}.
\end{gathered}}
\]

With one negative coefficient, crossing rigidity turns that cover into common subsurface geometry on the original surface. With mixed signs, the Schottky construction shows that intersecting translates of the common core really can occur.

That is the distinction I would use in formulating the general classification.