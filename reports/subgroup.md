# Classification of positive-entropy contacts with one negative coefficient

I obtain the classification in arbitrary dimension. There is a stronger geometric conclusion than atomicity of the projective identifications.

**The positive-entropy contacts are carried by common isometric subsurfaces of the active metrics.** More precisely, these are finitely many maximal common convex cores, with pairwise disjoint interiors in the surface. Outside these cores, in the balanced case, the contact currents are carried by a geodesic lamination.

The second-variation argument you propose works. There is also a more direct rigidity argument using the two orientations of the cross-ratio inequality. This gives the subsurface conclusion and applies to transverse crossings of zero-entropy contacts as well.

I give a proof of the proposed general theorem, using a modification of your Segre argument that avoids the pole-recovery step. I then prove the geometric classification, the second-variation assertion, and the entropy consequences.

These are research arguments developed here. I am not attributing the classification to an existing published theorem.

---

# 1. Statements

Let \(S\) be a closed oriented surface of genus \(g\geq 2\), and let \(X_i\) be finitely many distinct marked hyperbolic metrics. Write

\[
\rho_i:\Gamma=\pi_1(S)\longrightarrow \mathrm{PSL}_2(\mathbb R)
\]

for their holonomy representations, and \(\ell_i\) for their length functionals on geodesic currents.

Suppose

\[
H=\sum_i h_i\ell_i\geq 0
\]

on all geodesic currents. An index is active if \(h_i\neq 0\).

Entropy will mean measure-theoretic entropy of the geodesic flow, after normalizing a current to a probability measure in a reference metric. Positivity of entropy is independent of this choice.

## Theorem A — General coefficient balance

Suppose an ergodic contact measure \(\mu\) has positive entropy. Thus \(H(\mu)=0\).

Partition the active indices according to equality of their average lengths

\[
L_i=\frac{\ell_i(\mu)}{\ell_0(\mu)}.
\]

Then every class \(C\) satisfies

\[
\boxed{\sum_{i\in C}h_i=0.}
\]

In particular,

\[
\boxed{H(\mathbf 1)=0.}
\]

In fact, the proof produces a possibly finer partition into classes admitting measurable projective identifications of conditional endpoint configurations, with coefficient sum zero in each class.

## Theorem B — One negative coefficient

Suppose there is exactly one negative coefficient. Discard inactive indices and normalize so that

\[
H=\sum_{i=1}^{m}w_i\ell_i-\ell_0,
\qquad w_i>0.
\]

If there is a positive-entropy contact, then

\[
\boxed{\sum_{i=1}^{m}w_i=1.}
\]

For a tuple \(M=(M_1,\ldots,M_m)\) of orientation-preserving hyperbolic isometries, define

\[
K_M=
\left\{
\gamma\in\Gamma:
\rho_i(\gamma)M_i=M_i\rho_0(\gamma)
\text{ for every }i
\right\}.
\]

Consider those \(M\) for which \(K_M\) is non-elementary.

When \(\sum w_i=1\), the following assertions hold.

1. There are finitely many such tuples modulo the natural action of \(\Gamma\), at most \(2g-2\).
2. Each \(K_M\) is convex cocompact. Its convex core
   \[
   Y_M=\operatorname{Hull}(\Lambda K_M)/K_M
   \]
   has interior embedded in \(X_0\).
3. The interiors of the different maximal cores are disjoint. They are common isometric subsurfaces of all the active metrics, respecting the markings.
4. Every current carried by one of these cores is a contact.
5. Every ergodic positive-entropy contact is carried by one of these cores.
6. The remaining contact currents are carried by a geodesic lamination disjoint from the interiors of the cores.

Here a subsurface is understood in the surface cut along a multicurve. Two boundary components of its geodesic completion can project to the same geodesic of the original closed surface.

Consequently,

\[
\boxed{
\begin{aligned}
&\text{A positive-entropy contact exists}\\
&\quad\Longleftrightarrow\quad
\sum_i w_i=1
\text{ and the active holonomies are simultaneously}\\
&\hspace{103pt}\text{conjugate on a non-elementary subgroup.}
\end{aligned}
}
\]

Equivalently, one can require a common marked isometric subsurface of negative Euler characteristic.

## Corollary C — Unique-current contacts

If the projectivized contact face consists of a single current, that current has zero entropy.

More strongly, a positive-entropy contact forces infinitely many distinct closed-geodesic contact currents and a whole cone of contact currents supported on a common subsurface.

If all indices are active, the same conclusion holds for uniqueness of the projective current realizing the positive-entropy contact length ray.

I distinguish the last assertion from uniqueness of a length ray itself. A single length ray can have a very large fiber of currents.

---

# 2. The cross-ratio inequalities

I first establish precisely the inequalities used below, including the availability of both orientations.

For the boundary identifications, write

\[
\varphi_i:\partial_\infty X_0\longrightarrow
\partial_\infty X_i
\]

for the equivariant orientation-preserving homeomorphisms, with \(\varphi_0=\mathrm{id}\).

For an ideal point \(x\), abbreviate \(x_i=\varphi_i(x)\). Use homogeneous coordinates and write

\[
[x,y]=\det(x,y).
\]

## 2.1. Uniform lower bounds on segments

Choose smooth equivariant quasi-isometries between the universal covers. For a lifted reference geodesic \(v\), define \(b_i(v,t)\) to be its signed Busemann advancement in metric \(i\) toward its forward endpoint.

These are continuous additive cocycles satisfying

\[
b_0(v,t)=t,
\qquad
b_i(v,t)\geq c_i t-C_i
\]

for \(t\geq 0\). The latter estimate follows from uniform quasigeodesic stability.

Their periods are the corresponding translation lengths.

Put

\[
a(v,t)=\sum_i h_i b_i(v,t).
\]

We need the following useful fact.

**Lemma 2.1.** There is a constant \(C\) such that

\[
a(v,t)\geq -C
\]

for every \(v\) and \(t\geq 0\).

**Proof.** Work with initial and terminal lifts in a fixed compact fundamental region. Let \(\gamma\) be the deck transformation relating the terminal lift to that region.

For each metric choose frames \(R_i(v)\) sending the standard vertical axis to the geodesic joining the corresponding endpoints and with origin chosen by the Busemann coordinate of the image basepoint. These frames range over a compact set for lifts in the fundamental region.

Writing \(u\) for the terminal vector in that region, we have

\[
\rho_i(\gamma)
=
R_i(v)
\begin{pmatrix}
e^{b_i(v,t)/2}&0\\
0&e^{-b_i(v,t)/2}
\end{pmatrix}
R_i(u)^{-1}.
\]

There is a finite set \(D\subset\Gamma\) such that, for every possible pair of frames, some \(\delta\in D\) makes the leading trace coefficient of \(\rho_i(\gamma\delta)\) uniformly bounded away from zero simultaneously in all factors.

Indeed, the vanishing condition is that \(\delta\) send one prescribed ideal point to another. By equivariance, this is the same incidence condition in every factor. One can use the identity and two elements with no common fixed point, followed by compactness.

Thus, for a suitable \(\delta\in D\),

\[
\ell_i(\gamma\delta)=b_i(v,t)+O(1)
\]

uniformly in all factors. The hypothesis \(H(\gamma\delta)\geq 0\) proves the lemma. \(\square\)

Define the bounded measurable function

\[
u(v)=\inf_{t\geq 0}a(v,t).
\]

Additivity gives

\[
a(v,t)\geq u(v)-u(g_t v).
\]

For any invariant contact probability, the two sides have equal integrals. Consequently, for every fixed \(t\),

\[
a(v,t)=u(v)-u(g_t v)
\]

almost everywhere for that probability.

Two consequences will be useful.

- Along recurrent returns on which \(u\) also returns, the \(H\)-cost tends to zero.
- The absolute value of \(a(v,t)\) is uniformly bounded on the support of every contact probability, with a bound independent of that probability.

For the second assertion, first use the almost-everywhere equality and continuity for each fixed \(t\), then use a countable dense set of times.

This also shows that **every invariant probability supported on the closure of the union of contact supports is a contact**.

The identification of the integral of these cocycles with the length functionals follows from their periods and density of periodic orbit measures, or equivalently the usual geodesic-current interpretation of length cocycles.

## 2.2. Good axes

Call an oriented lifted geodesic \(a=(p,f)\) good if there exist \(\gamma_n\in\Gamma\) such that

\[
\ell_0(\gamma_n)\longrightarrow\infty,
\qquad
H(\gamma_n)\longrightarrow 0,
\]

and the ordered repelling and attracting fixed points of \(\gamma_n\) converge to \(p,f\).

The set \(\mathcal G\) of good axes is closed in the space of distinct ideal endpoint pairs, invariant under \(\Gamma\), and invariant under orientation reversal.

Every lifted geodesic in the support of a contact probability belongs to \(\mathcal G\).

To see this, choose a typical recurrent vector and returns \(t_n\to\infty\) for which the vector and \(u\) return simultaneously. The preceding frame expression, now with terminal frames converging to the initial ones, gives

\[
\ell_i(\gamma_n)=b_i(v,t_n)+o(1).
\]

It also gives convergence of the fixed points to the endpoints of the original lifted geodesic. The assertion on the full support follows by closedness.

This is an alternative to using Atkinson recurrence for the zero-mean cocycle \(a\).

## 2.3. Concatenating approximating periods

For \(a=(p,f)\), let \(P_a\) denote the rank-one spectral projector with image \(f\) and kernel \(p\).

For two good axes \(a=(p,f)\), \(b=(q,g)\), let

\[
R_i(a,b)=
\left|
\frac{[p_i,g_i][f_i,q_i]}
     {[p_i,f_i][q_i,g_i]}
\right|.
\]

Whenever the numerator is nonzero, the rank-one asymptotic for products gives

\[
\ell_i(\gamma_n\eta_n)
=
\ell_i(\gamma_n)+\ell_i(\eta_n)
+2\log R_i(a,b)+o(1).
\]

Indeed,

\[
e^{-\ell_i(\gamma_n)/2}\rho_i(\gamma_n)
\longrightarrow \pm P_{a_i},
\]

and similarly for \(b_i\), while the absolute trace of the product of projectors is exactly \(R_i\).

Nonnegativity of \(H\) therefore implies

\[
\boxed{\sum_i h_i\log R_i(a,b)\geq 0.}
\tag{2.1}
\]

Replacing \(\eta_n\) by \(\eta_n^{-1}\) gives the second inequality

\[
\boxed{
\sum_i h_i\log
\left|
\frac{[p_i,q_i][f_i,g_i]}
     {[p_i,f_i][q_i,g_i]}
\right|\geq 0.
}
\tag{2.2}
\]

Both inequalities apply to the good axes themselves, independently of whether their approximating periods belong to the support of the original measure.

This distinction matters for the geometric argument.

---

# 3. Proof of the general coefficient-balance theorem

I use your conditional-span approach, with two modifications.

- Replace the Segre tensor by a tensor of symmetric powers.
- Match finitely many conditional past samples between nearby futures, using sublinear mutual information.

The higher symmetric powers allow polynomial interpolation on the affine span. This eliminates the need to recover poles individually or transfer minimal circuits.

Let \(d\) denote the number of active indices throughout this section.

## 3.1. Coding and conditional endpoint laws

Choose \(\tau>0\) such that the time-\(\tau\) map \(T\) is ergodic for \(\mu\). Such times exist because an ergodic flow has at most countably many exceptional eigenfrequencies.

Choose a measurable bounded fundamental region for lifted unit tangent vectors. Coding a vector by its successive deck increments gives a stationary finite-alphabet process

\[
(\ldots,Z_{-1},Z_0,Z_1,\ldots).
\]

The alphabet is finite by compactness and proper discontinuity.

Write

\[
F=(Z_0,Z_1,\ldots),\qquad
P=(\ldots,Z_{-2},Z_{-1}).
\]

The future determines the forward endpoint \(f\), and the past determines the backward endpoint \(p\), in the coordinates of the chosen lift.

Moreover, there are \(c,C>0\) such that agreement of \(n\) future or past symbols determines the corresponding endpoints in every active factor to within

\[
Ce^{-cn}.
\tag{3.1}
\]

This follows because the respective lifted geodesic rays remain at bounded distance at time \(n\tau\). In the other metrics, use quasigeodesic stability and linear progress.

Let \(\lambda_F\) be the conditional law of the past endpoint tuple given \(F\).

We need two standard entropy consequences, which I detail because they are important for the argument.

### Endpoint diffuseness

There exist arbitrarily high probability restrictions of the forward endpoint law on which

\[
\nu(B(x,e^{-Cn}))\leq C'e^{-c'n}
\tag{3.2}
\]

for all sufficiently large \(n\), uniformly in \(x\). The same holds for the backward endpoint.

For the reference metric, this follows directly from Brin–Katok local entropy.

Indeed, on a compact lifted flow box, fixing the past and time coordinates to a sufficiently small fixed accuracy, and fixing the forward endpoint to accuracy \(e^{-2n\tau}\), puts a vector in a small forward Bowen ball of length \(n\).

There are finitely many bins needed for the past and time coordinates. On a high-probability uniform Brin–Katok set, these balls have exponentially small mass. Projection gives the claimed estimate for the restricted endpoint law.

The boundary identifications between the metrics are bi-Hölder, so increasing \(C\) gives simultaneous estimates in all factors.

One can take the high-probability restriction to be measurable in \(F\). For example, retain futures whose conditional probability of belonging to the original good set is at least \(1/2\). This loses at most twice the exceptional probability and at most doubles the restricted small-ball bound.

### Conditional non-atomicity

Write \(H_n\) for the block entropy of the increment process and \(h\) for its entropy rate. For \(P^{(n)}=(Z_{-n},\ldots,Z_{-1})\), stationarity gives

\[
I(F;P^{(n)})
=
H_n-nh=o(n).
\tag{3.3}
\]

The equality uses the reverse entropy-rate formula.

If \(P_1,P_2\) are independent conditional pasts given \(F\), then

\[
I(P_1;P_2^{(n)})\leq I(F;P_2^{(n)})=o(n).
\]

If \(\lambda_F\) had atoms on a positive-measure set of futures, the two conditional samples would have identical past endpoints with positive probability.

Restrict the first endpoint to a high-probability diffuse set as in (3.2). By (3.1), equality of endpoints implies an exponentially accurate prediction of the first endpoint from the second past block.

Under the independent product of the two marginal laws, this prediction succeeds with exponentially small probability.

This contradicts the elementary information inequality

\[
D(\mathbb P\Vert\mathbb Q)
\geq
\mathbb P(A)\log\frac1{\mathbb Q(A)}-\log 2.
\tag{3.4}
\]

Thus \(\lambda_F\) is nonatomic almost surely.

The reversed argument establishes nonatomicity of future endpoints conditional on the past.

## 3.2. The symmetric-power conditional span

Use projective charts in each factor in which the actual future \(f_i\) is sent to infinity. Locally we can write these coordinates as

\[
y_i=\frac{1}{p_i-f_i}.
\]

The coordinates are bounded on endpoint configurations arising from our bounded lift, after choosing finitely many appropriate charts.

Consider the polynomial embedding

\[
\mathcal V(y)
=
\bigotimes_{i=1}^{d}(1,y_i,\ldots,y_i^d).
\]

This is the affine version of

\[
\bigotimes_{i=1}^{d}\operatorname{Sym}^{d}(\mathbb R^2).
\]

Define

\[
E(F)=\operatorname{span}
\{\mathcal V(y(p)):p\in\operatorname{supp}\lambda_F\}.
\]

The dimension of this space is almost surely constant.

Indeed, when one shifts the future, the old conditional past distribution, transformed by the deck increment, is a component of the new conditional distribution. Hence there is an inclusion

\[
A(Z_0)E(F)\subseteq E(\sigma F)
\]

in the corresponding homogeneous tensor representation. The transformation is invertible. Stationarity forces equality of dimensions, and ergodicity makes their common dimension constant.

Thus the spaces are equivariant almost surely.

Let

\[
A(F)=\operatorname{aff}
\{y(p):p\in\operatorname{supp}\lambda_F\}.
\]

The crucial conclusion is

\[
\boxed{\mathcal V(A(F))\subseteq E(F).}
\tag{3.5}
\]

### Proof of (3.5)

Center the reciprocal coordinates at the actual past point, so both the actual past and future become \(0,\infty\).

In the frame coordinates of Section 2, the transformation along an orbit of length \(n\tau\) is exactly the diagonal scaling

\[
x_i\longmapsto e^{-b_i(v,n\tau)}x_i.
\]

Write \(\widehat E(v)\) for the conditional span in these centered coordinates.

The induced diagonal action on monomials indexed by \(\alpha=(\alpha_1,\ldots,\alpha_d)\) has weights

\[
\exp\left(-\sum_i\alpha_i b_i(v,n\tau)\right).
\]

By the ergodic theorem,

\[
\frac1n b_i(v,n\tau)\longrightarrow \tau L_i>0.
\]

Apply recurrence to the measurable Grassmannian-valued function \(\widehat E\).

For any two nonzero Plücker coordinates of \(\widehat E(v)\), their ratio must have exponential growth rate zero. Otherwise the ratio could not return arbitrarily close to its original nonzero finite value.

Thus all nonzero Plücker coordinates have the same total \(L\)-weight.

It follows that \(\widehat E(v)\) is invariant under the one-parameter diagonal group induced by

\[
D_t(x)_i=t^{L_i}x_i,\qquad t>0.
\]

Disintegrating over \(F\), this proves that, for fixed \(F\), the algebraic set

\[
V(F)=\{y:\mathcal V(y)\in E(F)\}
\]

is invariant under the weighted dilations

\[
y\longmapsto a+D_t(y-a)
\]

centered at almost every actual conditional past \(a\), hence at every point of the conditional support by continuity.

For two such centers \(a,b\), composing one dilation with an inverse dilation gives translation by

\[
(I-D_t)(a-b).
\]

Letting \(t\downarrow 0\) gives translation by \(a-b\).

Because \(V(F)\) is cut out by polynomial equations, invariance under integer multiples of a translation implies invariance under every real multiple. Apply this to all differences of conditional support points.

This proves (3.5).

Conversely, every affine equation vanishing on the conditional support is one of the linear functionals on the tensor coordinates. Consequently \(V(F)\subseteq A(F)\).

We have therefore proved the stronger identity

\[
\boxed{V(F)=A(F).}
\tag{3.6}
\]

In particular, every polynomial of degree at most \(d\) in each variable that vanishes on the conditional support vanishes on its whole affine span.

This is the interpolation property that will replace the pole argument.

## 3.3. Parallel classes

Let \(W(F)\) be the direction space of \(A(F)\). Denote the coordinate linear forms on this space by

\[
l_i(v)=v_i.
\]

Each is nonzero by conditional non-atomicity and injectivity of the boundary identifications.

Declare \(i\sim j\) if \(l_i,l_j\) are proportional.

Equivalently, there are \(a\neq 0,b\) such that

\[
y_i=a y_j+b
\]

on the conditional support.

Returning to projective coordinates, this means precisely that there is a projectivity \(M_{ij}(F)\) taking \(f_j\) to \(f_i\) and all corresponding conditional past points \(p_j\) to \(p_i\).

It is unique because there are infinitely many conditional past points.

The parallel partition is invariant under the coding transformation, because the projective transformations between reciprocal charts are affine. It is therefore almost surely constant.

Furthermore, \(A(F)\) is invariant under the weighted dilation centered at an actual past. If \(i\sim j\), the relation between their direction forms remains true after applying that dilation. Therefore

\[
\boxed{i\sim j\ \Longrightarrow\ L_i=L_j.}
\tag{3.7}
\]

We now need to prove that each parallel class has coefficient sum zero.

## 3.4. Matching conditional pasts at two futures

This is the information-theoretic step.

Choose \(k\) conditionally independent past samples given \(F\). For \(m\) past symbols of each sample, write the resulting data as \(Z_m\).

Conditional independence and (3.3) give

\[
I(F;Z_m)\leq k(H_m-mh)=o(m).
\tag{3.8}
\]

We may fix \(k\) sufficiently large and restrict to a positive-probability event with all the following properties.

- The sampled tensors span \(E(F)\).
- Some spanning subfamily has least singular value bounded below.
- Three of the sampled past points are uniformly separated in every factor.
- All endpoint configurations lie in fixed usable charts.
- The affine spaces \(A(F)\) belong to a compact family of fixed dimension, on which proportional and nonproportional coordinate directions retain their partition in the limit.
- The future satisfies the exponential small-ball estimates in every factor.

These restrictions are possible by conditional non-atomicity, finite dimensionality, and ordinary compact restriction of measurable data.

Fix a large constant \(N\).

We can find, for arbitrarily large \(n\), two such good sample configurations over futures \(F_n,G_n\) having the following properties.

Writing their future endpoints as \(f_i,g_i\), and their matched past samples as \(p_{ij},q_{ij}\), we have

\[
\begin{aligned}
&\max_i |g_i-f_i|\longrightarrow 0,\\
&|g_i-f_i|\geq e^{-Cn}\quad\text{for every }i,\\
&|p_{ij}-q_{ij}|=O(e^{-Nn})\quad\text{for every }i,j.
\end{aligned}
\tag{3.9}
\]

Here \(C\) is fixed independently of \(N\).

**Proof.** Take sufficiently many past symbols, a fixed multiple of \(Nn\), for the last estimate to follow from matching past blocks. Append the first \(\lfloor\sqrt n\rfloor\) future symbols to the data. This adds only \(o(n)\) information.

The total information between the future and these data is still \(o(n)\).

If no desired pair exists, then for every fixed value of the data admitting a good configuration, choose one good witness. Every other good configuration with those data must have its future in the union of the \(d\) endpoint balls of radius \(e^{-Cn}\) about the corresponding witness endpoints.

By the restricted small-ball estimate, the event so obtained has exponentially small probability under the independent product of the future and data marginal laws. Its actual probability is bounded below by the probability of the good event.

This contradicts (3.4).

Matching the short future prefix ensures the futures approach each other. \(\square\)

This is the point at which the zero-information principle is used. No separate regularity estimate for a map recovering \(E\) or the poles is required.

## 3.5. The two-order comparison

For notational simplicity suppress \(n\).

Set

\[
\delta_i=g_i-f_i,\qquad
y_{ij}=\frac1{p_{ij}-f_i}.
\]

Use (2.1) on the two good geodesics with endpoints

\[
(p_j,f),\qquad (q_k,g).
\]

The inequality becomes

\[
\sum_i h_i
\left(
\log|1-\delta_i y_{ij}|
-
\log|1-\delta_i y_{ik}|
\right)
\geq -O(e^{-Nn}),
\]

where matching \(q_k\) to \(p_k\) accounts for the error.

Interchange the sampled past indices \(j,k\), keeping the futures in their original roles. This gives the reverse bound.

Hence the function

\[
R(y)=\sum_i h_i\log|1-\delta_i y_i|
\]

satisfies

\[
|R(y_j)-R(y_k)|=O(e^{-Nn})
\tag{3.10}
\]

on the spanning samples.

Now collapse each parallel class to a representative.

For a class \(C\), write

\[
H_C=\sum_{i\in C}h_i
\]

and select a representative \(r(C)\).

The projectivities associated with \(F\) and \(G\) for this class are \(O(e^{-Nn})\)-close. Indeed, they are determined by three matched, uniformly separated past points.

Projective invariance of cross ratios therefore shows that (3.10) remains true after replacing \(R\), up to an additive constant, by

\[
R_*(y)=
\sum_C H_C\log|1-\delta_{r(C)}y_{r(C)}|.
\tag{3.11}
\]

Classes with \(H_C=0\) disappear completely.

## 3.6. Highest-degree interpolation

Suppose some \(H_C\neq 0\), and let

\[
D=\max_{H_C\neq 0}|\delta_{r(C)}|.
\]

By (3.9),

\[
D\longrightarrow 0,\qquad D\geq e^{-Cn}.
\]

Taylor-expand (3.11) through degree \(d\):

\[
Q(y)=
-\sum_{H_C\neq0} H_C
\sum_{k=1}^{d}\frac{\delta_{r(C)}^k y_{r(C)}^k}{k}.
\]

Equations (3.10)–(3.11) imply that, after subtracting an appropriate constant,

\[
Q(y_j)=O(D^{d+1}+e^{-Nn})
\]

on the spanning samples.

The uniform spanning condition and (3.5) imply the same bound on any fixed bounded portion of \(A(F)\). Explicitly, the tensor of any bounded point of \(A(F)\) is a linear combination of the spanning tensors with uniformly bounded coefficients.

Take the degree-\(d\) homogeneous part along the affine space, using finite differences in bounded directions. We obtain

\[
\left\|
\sum_{H_C\neq0}
H_C\delta_{r(C)}^d
l_{r(C)}^{\otimes d}
\right\|
=
O(D^{d+1}+e^{-Nn}).
\tag{3.12}
\]

Choose \(N>dC\) and divide by \(D^d\). Pass to a subsequence on which the direction spaces and normalized displacements converge.

This gives

\[
\sum_{H_C\neq0}
H_C a_C^d l_{r(C)}^{\otimes d}=0,
\qquad
\max_C|a_C|=1.
\tag{3.13}
\]

The forms \(l_{r(C)}\) are pairwise nonproportional.

We use the following elementary fact.

**Lemma 3.1.** If \(l_1,\ldots,l_k\) are nonzero pairwise nonproportional linear forms, then their \(D\)-th symmetric powers are linearly independent whenever \(D\geq k-1\).

**Proof.** To isolate \(l_j^{\otimes D}\), for every \(i\neq j\) choose a vector \(v_i\) annihilated by \(l_i\) but not by \(l_j\). Complete this list to \(D\) vectors on which \(l_j\) is nonzero. Evaluate the proposed tensor relation on that list. All terms except the \(j\)-th vanish. \(\square\)

There are at most \(d\) classes. Thus (3.13) is impossible.

We conclude that

\[
\boxed{H_C=0\quad\text{for every parallel class }C.}
\]

By (3.7), every equal-average-length class is a union of these parallel classes.

This proves Theorem A. \(\square\)

### Comment on the proposed circuit proof

Your minimal-circuit idea is also sound at its algebraic core. On a minimal circuit of size at least three, the squares of the coordinate forms are independent. Indeed, write the last form as a linear combination of an independent family with all coefficients nonzero. Its square has mixed terms that none of the other squares have.

The symmetric-power version has the advantage that it deals with all the different projective directions at once. It also makes the required quantitative approximation explicit through the matched conditional samples.

---

# 4. The decisive rigidity for one negative coefficient

Now assume

\[
H=\sum_{i=1}^{m}w_i\ell_i-\ell_0
\]

with \(w_i>0\).

By Theorem A, a positive-entropy contact implies that there is a single parallel class, all the active means are equal, and

\[
\sum_i w_i=1.
\tag{4.1}
\]

From this point through the geometric classification, only (4.1) and nonnegativity of \(H\) are needed.

In particular, the following rigidity applies to zero-entropy contacts too.

## 4.1. Complementary cross ratios

Suppose two good axes \(a=(p,f)\), \(b=(q,g)\) cross transversely.

The cyclic order of the four endpoints is the same in all factors. Put

\[
r_i=
\left|
\frac{[p_i,q_i][f_i,g_i]}
{[p_i,f_i][q_i,g_i]}
\right|.
\]

Then \(0<r_i<1\), and the other absolute cross ratio in (2.1) equals \(1-r_i\), by the determinant identity.

Our two inequalities give

\[
\sum_i w_i\log r_i\geq \log r_0,
\tag{4.2}
\]

\[
\sum_i w_i\log(1-r_i)\geq \log(1-r_0).
\tag{4.3}
\]

Set \(\bar r=\sum_i w_i r_i\). Jensen's inequality gives

\[
r_0\leq \prod_i r_i^{w_i}\leq \bar r,
\]

and

\[
1-r_0\leq \prod_i(1-r_i)^{w_i}\leq 1-\bar r.
\]

Every inequality must be an equality.

Strict concavity of the logarithm proves

\[
\boxed{r_i=r_0\quad\text{for every active }i.}
\tag{4.4}
\]

Thus every transverse crossing of good axes has exactly the same cross ratio in all active metrics.

Equivalently, the intersection angles are preserved.

This equality is much stronger than a second-order obstruction.

## 4.2. Resolving a crossing produces further good axes

**Lemma 4.1.** If \(a,b\in\mathcal G\) cross, every chord joining two of their four endpoints is in \(\mathcal G\).

**Proof.** Take approximating periods \(\gamma_n,\eta_n\) for the two axes.

By (4.4), both product corrections have limiting \(H\)-cost zero, since \(\sum_i w_i=1\).

Hence

\[
H(\gamma_n\eta_n)\longrightarrow0,
\qquad
H(\gamma_n\eta_n^{-1})\longrightarrow0.
\]

The products have lengths tending to infinity. Their limiting projectors show that their axes converge to the corresponding reconnected chords.

Using inverses and the two product orders yields the four additional chords. \(\square\)

This closure under resolving a crossing is what allows projective rigidity to propagate.

---

# 5. A single projectivity at each crossed axis

Fix a good axis \(a=(x,y)\) crossed by some other good axis.

For each metric choose a projective normalization with

\[
x_i=0,\qquad y_i=\infty.
\]

An axis crossing \(a\) has endpoints of opposite signs in these coordinates.

Let \(B_+\) be the positive endpoints of all good axes crossing \(a\), and \(B_-\) their negative endpoints.

If \(0<b<b'\) belong to \(B_+\), Lemma 4.1 gives the good axes

\[
(0,b'),\qquad (b,\infty).
\]

These cross. Applying (4.4) shows

\[
\frac{b_i}{b_i'}=\frac{b}{b'}.
\]

Thus the boundary identification on \(B_+\) is multiplication by a fixed positive scalar.

Exactly the same argument applies on \(B_-\). Applying (4.4) to the original axis and one crossing axis shows that the two scalars coincide.

Undoing the normalization gives a unique tuple \(M(a)\) of orientation-preserving projectivities identifying

- the two endpoints of \(a\),
- the two endpoints of every good axis crossing \(a\).

In particular,

\[
\boxed{
a,b\in\mathcal G,\quad a\pitchfork b
\quad\Longrightarrow\quad
M(a)=M(b).
}
\tag{5.1}
\]

The equality follows because the two tuples agree on four distinct endpoints.

Uniqueness also establishes equivariance:

\[
M_i(\gamma a)
=
\rho_i(\gamma)M_i(a)\rho_0(\gamma)^{-1}.
\tag{5.2}
\]

Notice that there is no entropy assumption in this argument.

---

# 6. Recurrence produces a common non-elementary subgroup

Let \(a,b\) be two crossing, birecurrent contact axes. They may belong to different contact measures.

Write \(M=M(a)=M(b)\).

By recurrence of \(a\), there are return deck transformations \(\gamma_n\) for which

\[
\gamma_n^{-1}a\longrightarrow a
\]

in the space of lifted axes.

Eventually \(\gamma_n^{-1}a\) crosses \(b\). Equations (5.1) and (5.2) give

\[
\rho_i(\gamma_n)M_i=M_i\rho_0(\gamma_n)
\]

for every \(i\).

In other words,

\[
\gamma_n\in K_M.
\]

Forward and backward returns along \(a\) show that both endpoints of \(a\) belong to \(\Lambda K_M\). Indeed, the orbit of a fixed point under these return elements stays a bounded distance from points going to the respective ends of \(a\).

Apply the same argument to \(b\).

The limit set of \(K_M\) contains the four distinct endpoints of the crossing axes. Hence \(K_M\) is non-elementary.

We have proved

\[
\boxed{
\text{Every pair of crossing birecurrent contact axes is carried
by a common non-elementary equalizer }K_M.
}
\tag{6.1}
\]

The argument includes periodic axes. For them, positive and negative powers of the period give the required returns.

This is stronger than what one obtains by producing a positive-measure atom of a measurable projectivity.

---

# 7. Why these groups give embedded subsurfaces

Let \(M\) be any tuple with \(K_M\) non-elementary.

By definition,

\[
\ell_i(\gamma)=\ell_0(\gamma)
\quad\text{for every }\gamma\in K_M
\]

and every active \(i\). Consequently,

\[
H(\gamma)=0\quad(\gamma\in K_M).
\tag{7.1}
\]

Also,

\[
\varphi_i|_{\Lambda K_M}=M_i|_{\Lambda K_M}.
\tag{7.2}
\]

This follows first on attracting fixed points, then by density.

The axes of hyperbolic elements of a non-elementary Fuchsian group are dense in the distinct-pair space of its limit set. Taking powers in (7.1) shows that every chord in

\[
(\Lambda K_M)^2\setminus\Delta
\]

is good.

## 7.1. Distinct labels have disjoint convex hull interiors

Let \(M,N\) be two such tuples, and write

\[
A=\Lambda K_M,\qquad B=\Lambda K_N.
\]

Suppose some chord with endpoints in \(A\) crosses some chord with endpoints in \(B\).

Choose an open product of endpoint neighborhoods preserving that crossing.

By (4.4), the cross ratio of every such pair of chords is preserved in each factor.

Normalize by \(M_i^{-1}\) and put

\[
T_i=M_i^{-1}N_i.
\]

For \(x,y\in A\) and \(u,v\in B\) in the prescribed neighborhoods, this gives

\[
\operatorname{cr}(x,y,T_i u,T_i v)
=
\operatorname{cr}(x,y,u,v).
\]

Fix \(y,u,v\) and vary \(x\) over the infinite nearby subset of \(A\).

Both sides are rational functions of \(x\). Equality on an infinite subset implies equality as rational functions. Comparing their zero and pole forces

\[
T_i u=u,\qquad T_i v=v.
\]

Varying the endpoints of the second chord produces at least three fixed points of \(T_i\). Thus \(T_i=\mathrm{id}\).

We conclude \(M=N\).

Therefore distinct tuples admit no alternating pair of chords.

For completeness, if two perfect closed subsets \(A,B\) of the circle admit no alternating pair, their convex hull interiors are disjoint. Indeed, take \(b\in B\setminus A\) in a complementary interval \((u,v)\) of \(A\). A point of \(B\) outside \([u,v]\) would give an alternating pair with \(u,v\). Thus \(B\subseteq[u,v]\). The containment case \(B\subseteq A\) itself admits alternating pairs by perfection.

Consequently,

\[
\boxed{
M\neq N
\quad\Longrightarrow\quad
\operatorname{int}\operatorname{Hull}(\Lambda K_M)
\cap
\operatorname{int}\operatorname{Hull}(\Lambda K_N)
=\varnothing.
}
\tag{7.3}
\]

Here the limit sets are expressed in the reference universal cover.

## 7.2. Embedded interiors and finite generation

Put

\[
C_M=\operatorname{Hull}(\Lambda K_M).
\]

The tuple associated with \(\gamma C_M\) is \(\gamma M\), with the action in (5.2).

If \(\gamma\notin K_M\), the tuples \(M\) and \(\gamma M\) are different. By (7.3),

\[
\gamma\operatorname{int}C_M\cap\operatorname{int}C_M
=\varnothing.
\]

Thus

\[
U_M=\operatorname{int}C_M/K_M
\]

embeds in \(X_0\), and its inclusion is \(\pi_1\)-injective.

Here is an elementary finite-type argument for this situation.

Take compact connected essential subsurfaces in \(U_M\) containing a fixed pair of noncommuting loops. Cap any null-homotopic boundary components by disks in \(U_M\).

Every boundary curve is then essential in \(S\) by incompressibility. Euler characteristic is bounded below by \(\chi(S)\).

Choose such a compact subsurface with minimal Euler characteristic, and among those with maximal genus.

Any larger compact essential subsurface containing it in its interior can only add annuli: otherwise Euler characteristic decreases. An annulus connecting two different boundary components would raise the genus. Hence all the additions are collars.

Every compact subset is contained in a larger subsurface of the indicated kind. It follows that the chosen compact subsurface carries \(\pi_1(U_M)\).

Thus \(K_M\) is finitely generated.

A finitely generated subgroup of a cocompact Fuchsian group has no parabolics and is convex cocompact unless elementary. Hence

\[
Y_M=C_M/K_M
\]

is compact with geodesic boundary.

The projection of its interior is embedded. Its boundary geodesics can only coincide or be disjoint from boundary geodesics of the other cores, since a transverse boundary crossing would produce intersecting interiors.

The same construction works in every active metric, because the marked boundary identifications preserve cyclic order and (7.2) identifies the relevant convex hulls by isometries.

This proves the common marked subsurface assertion.

## 7.3. Finiteness

The different interiors modulo \(\Gamma\) are disjoint.

Each compact non-elementary convex core has

\[
\operatorname{area}(Y_M)
=-2\pi\chi(Y_M)\geq 2\pi.
\]

As

\[
\operatorname{area}(S)=4\pi(g-1),
\]

there are at most \(2g-2\) of them.

When the active metrics are distinct, none of these groups can be finite index. In that case the limit set would be the entire boundary circle, and (7.2) would make the boundary conjugacies globally Möbius, giving equality of the marked metrics.

---

# 8. Classification of the contact support

Let \(\mathscr C\) be the closed flow-invariant union of the trapped geodesic sets of the finitely many common cores.

By (7.1) and density of axes in the limit-pair spaces, each of these trapped sets is contained in the closure of the union of contact supports.

Conversely, consider a birecurrent contact geodesic outside \(\mathscr C\).

It cannot cross another birecurrent contact geodesic, by (6.1).

It also cannot enter the interior of a common convex core. If it did, its endpoints would separate points of the core's limit set. There would then be a hyperbolic element of the core subgroup whose axis crossed the given geodesic, by density of axes. That periodic contact and the given recurrent geodesic would contradict (6.1).

Thus all the birecurrent contact geodesics outside the cores are mutually noncrossing, including under deck translation.

Their closure defines a geodesic lamination \(\mathcal L\), disjoint from the interiors of the cores.

For any contact probability, recurrence holds almost everywhere. Hence its support is contained in

\[
\boxed{\mathscr C\ \cup\ T^1\mathcal L.}
\tag{8.1}
\]

Conversely, the uniform segment bound proved in Section 2 shows that every invariant measure supported on this set is a contact.

This gives an exact contact-face description: the cone of currents carried by the union of the common trapped sets and the residual lamination.

The individual lamination may depend on \(H\). The maximal common cores are determined by the active holonomies.

## 8.1. Why the residual lamination has zero entropy

This can be seen directly from the conditional entropy argument already used.

Suppose a positive-entropy measure were supported on a geodesic lamination. Work in two disjoint small past and future boundary arcs.

A set of noncrossing chords between the arcs is monotone in the appropriate endpoint orders. Its vertical sections can contain more than one point for at most countably many future endpoints. Indeed, the interiors of the corresponding nontrivial past intervals are disjoint.

The future marginal of a positive-entropy measure is nonatomic, while its conditional past distributions are nonatomic by Section 3.

These facts are incompatible with such a monotone set.

It follows that every invariant probability supported on the lamination has zero entropy.

This also follows from the Birman–Series theorem and standard entropy-dimension arguments.

An ergodic positive-entropy contact must therefore be carried by one of the finitely many common cores.

Conversely, a non-elementary convex cocompact group supports positive-entropy invariant probabilities on its trapped geodesic set, for example its Bowen–Margulis probability.

This completes the proof of Theorem B. \(\square\)

---

# 9. Atomicity of the measurable projective identifications

The geometric proof already implies the desired atomicity.

For each common core there are countably many lifts. Consequently the set of possible projective identification tuples on the lifted trapped sets is countable.

Almost every geodesic of a positive-entropy ergodic contact is carried by one of these lifted trapped sets.

Moreover, two distinct such tuples can agree on at most two ideal points in any factor where they differ. The exceptional collection of endpoints is countable.

Since the endpoint marginals are nonatomic, almost every forward endpoint determines its tuple uniquely. The same is true of the backward endpoint.

Therefore the common tuple is measurable from both endpoints separately, and its distribution is purely atomic.

This also establishes that any future-measurable tuple produced by Theorem A must coincide almost everywhere with the geometric tuple. Conditional on a typical future, one of the countably many geometric tuples occurs on a positive-measure set of pasts. Agreement on those pasts forces equality of the projectivities.

Thus

\[
\boxed{\text{The measurable projective identifications are purely atomic.}}
\]

The atoms form a single \(\Gamma\)-orbit for an ergodic measure, modulo the choice of lifts.

In particular, the proposed zero-information-dimension statement is substantially strengthened in the one-negative case.

---

# 10. The proposed second-variation proof

I now give the direct variation argument. It is independently useful, and it confirms the sign mechanism in your question.

Suppose we have established

\[
\sum_i h_i=0,\qquad h_0=-1,\qquad h_i>0\quad(i>0),
\]

and have a measurable tuple of common projectivities determined by both past and future.

Disintegrate by this tuple.

Because the tuple is measurable from the future, conditioning further on its value does not change the conditional past law given the future. The reversed assertion holds as well.

Thus, for almost every tuple value, both conditional endpoint laws in its fiber are nonatomic.

Restrict to a compact Lusin set of tuple values on which the conditional measures vary weakly continuously. Restrict to endpoint boxes with separated past and future arcs.

Suppose there is a nonisolated tuple in this compact set. Normalize it to the identity and write a sequence of distinct nearby tuples as

\[
M_{i,n}=\exp B_{i,n},
\qquad B_{i,n}\in\mathfrak{sl}_2(\mathbb R),
\qquad B_{0,n}=0.
\]

Set

\[
t_n=\max_i\|B_{i,n}\|,
\qquad
S_n=\sum_i h_iB_{i,n}.
\]

Thus \(t_n\to0\).

## 10.1. The determinant expansion

For \(x\neq y\), define

\[
D_B(x,y)=\frac{[x,By]}{[x,y]}.
\]

Since \(B\) is traceless,

\[
D_B(y,x)=-D_B(x,y).
\tag{10.1}
\]

Also,

\[
B^2=-\det(B)I.
\]

Therefore

\[
\boxed{
\log\left|\frac{[x,e^B y]}{[x,y]}\right|
=
D_B(x,y)
+\frac12\left(-\det B-D_B(x,y)^2\right)
+O(\|B\|^3).
}
\tag{10.2}
\]

The remainder is uniform on compact sets away from the diagonal.

Use the orientation-reversed inequality (2.2). For an old geodesic \((p,f)\) and a new geodesic \((q,g)\), its normalized expression is

\[
\sum_i h_i
\left[
\log\left|\frac{[p,e^{B_{i,n}}q]}{[p,q]}\right|
+
\log\left|\frac{[f,e^{B_{i,n}}g]}{[f,g]}\right|
\right]\geq0.
\tag{10.3}
\]

The denominators internal to the two geodesics cancel because the lifts of the projectivities have determinant one and the coefficients sum to zero.

## 10.2. The first variation

I claim that

\[
\boxed{\|S_n\|=O(t_n^2).}
\tag{10.4}
\]

Otherwise take a subsequence with

\[
\frac{\|S_n\|}{t_n^2}\longrightarrow\infty,
\qquad
\frac{S_n}{\|S_n\|}\longrightarrow U,
\qquad \|U\|=1.
\]

Fix two limiting supported geodesics \((p,f),(q,g)\) with distinct corresponding endpoints.

Weak continuity of the fibers allows us to approximate either one by a new-fiber geodesic while keeping the other in the old fiber.

Divide (10.3) by \(\|S_n\|\) and apply (10.2). We obtain

\[
D_U(p,q)+D_U(f,g)\geq0.
\]

Exchanging the two assignments and using (10.1) gives the reverse inequality.

Consequently,

\[
D_U(p,q)+D_U(f,g)=0.
\tag{10.5}
\]

Fix \(q,g\), then fix a suitable \(f\) and vary \(p\) over its infinitely many conditional values.

Equation (10.5) says that the rational function

\[
p\longmapsto\frac{[p,Uq]}{[p,q]}
\]

is constant on an infinite set. Hence \(Uq\) is proportional to \(q\).

There are infinitely many possible \(q\). A nonzero traceless matrix cannot have infinitely many projective eigenlines.

Thus \(U=0\), contradicting \(\|U\|=1\).

This proves (10.4).

A technical point here is that one does not need an estimate on the rate at which the endpoint configurations approach their limits. The summed linear term is exactly linear in \(S_n\). The division by \(\|S_n\|\) is therefore legitimate.

## 10.3. The second variation

Pass to a subsequence with

\[
\frac{S_n}{t_n^2}\longrightarrow C,
\qquad
\frac{B_{i,n}}{t_n}\longrightarrow V_i.
\]

At least one \(V_i\) is nonzero, and \(V_0=0\).

For any fixed separated limiting pair of supported geodesics, divide (10.3) by \(t_n^2\). We obtain

\[
\begin{aligned}
0\leq{}&
D_C(p,q)+D_C(f,g)\\
&+\frac12\sum_{i>0}w_i
\left(
-2\det V_i
-D_{V_i}(p,q)^2
-D_{V_i}(f,g)^2
\right).
\end{aligned}
\tag{10.6}
\]

Choose a past point \(p\) that is not a projective eigenline of at least one nonzero \(V_i\). This excludes only a finite set.

By conditional non-atomicity choose two distinct supported futures \(f,g\) over this past \(p\).

Because the past marginal is nonatomic, approximate \((p,g)\) within the limiting support by geodesics \((q,g')\) with

\[
q\neq p,\qquad q\to p,\qquad g'\to g.
\]

In (10.6), the terms involving \(f,g'\) stay bounded.

In a local affine coordinate near \(p\),

\[
D_C(p,q)=O(|q-p|^{-1}),
\]

whereas for the chosen nonzero \(V_i\),

\[
D_{V_i}(p,q)^2
\sim \frac{c}{|q-p|^2}
\]

with \(c>0\).

Every squared singular term has a negative coefficient in (10.6), since all nonreference weights are positive.

The right-hand side therefore tends to \(-\infty\), a contradiction.

This establishes the proposed second-variation obstruction.

The order of limits is essential:

1. Fix a separated limiting configuration.
2. Take the projectivity variation limit.
3. Only then let the two past endpoints approach each other.

No uniform third-order Taylor estimate near colliding endpoints is being assumed.

We have proved that every good Lusin compact of tuple values has no accumulation point, hence is finite. Taking countably many such compact restrictions proves pure atomicity.

So your proposed second-variation proof works, including its \(O(t^2)\) first-variation estimate.

The complementary-cross-ratio argument of Sections 4–8 yields additional geometric information without needing this variation analysis.

---

# 11. Sharp consequences

## 11.1. Zero entropy for a unique contact current

Suppose the contact cone is a single ray.

If its current has positive entropy, its ergodic decomposition has a positive-entropy component. Every ergodic component is a contact, by nonnegativity of \(H\).

Theorem B supplies a non-elementary subgroup \(K_M\). For every \(\gamma\in K_M\),

\[
H(\gamma)=0.
\]

There are infinitely many distinct primitive closed geodesics in such a subgroup, yielding distinct contact-current rays.

This contradicts uniqueness.

Therefore

\[
\boxed{\text{A unique projective contact current has zero entropy.}}
\]

In the balanced one-negative case, we get more. If a contact current is unique, there are no common non-elementary cores, so the entire contact face is carried by the residual lamination.

The unique current must consequently be a uniquely measured lamination, allowing a simple closed geodesic as the periodic case.

When every index is active, a positive-entropy contact has projective length vector

\[
[1:\cdots:1],
\]

and every closed geodesic in the common subgroup has that same projective vector. Thus even uniqueness in the fiber of that projective length vector is impossible.

With inactive coordinates, the latter fiber statement requires qualification, since the inactive lengths can vary within the common subgroup.

## 11.2. Exact maximum entropy

In the reference metric, let \(\delta(K_M)\) denote the critical exponent of the convex cocompact group \(K_M\).

The topological entropy of the trapped flow of its convex core equals \(\delta(K_M)\), and the Bowen–Margulis measure attains it.

The core projection is injective in the interior, with at most finite boundary identifications, so the entropy is preserved upon projection to the closed surface.

Hence, provided the contact face is nonempty,

\[
\boxed{
\sup_{\substack{\mu\text{ invariant probability}\\H(\mu)=0}}
h_\mu(g_1)
=
\begin{cases}
\max_M \delta(K_M),&\text{if such cores exist},\\
0,&\text{otherwise}.
\end{cases}
}
\]

The maximum is attained.

For distinct active metrics, every such core is proper and convex cocompact, giving

\[
0<\delta(K_M)<1.
\]

Thus the contact entropy is strictly below the full entropy of the reference hyperbolic surface.

## 11.3. The off-diagonal cases

For one negative coefficient, without assuming balance, put

\[
s=\sum_i w_i.
\]

Theorem A shows that \(s\neq1\) rules out positive entropy.

There is a further distinction when \(s>1\).

For a transverse crossing, the two Jensen inequalities would imply

\[
r_0^{1/s}+(1-r_0)^{1/s}\leq1.
\]

For \(0<r_0<1\) and \(s>1\), the left-hand side is strictly greater than one.

Therefore

\[
\boxed{s>1\quad\Longrightarrow\quad
\text{the contact support is a geodesic lamination}.}
\]

For \(s<1\), Theorem A gives zero entropy. The same elementary crossing argument does not exclude transverse crossings in that case.

## 11.4. Triples

For three active indices, Theorem A immediately gives that every positive-entropy contact has equal average lengths in all three metrics and that the support plane contains the diagonal.

There are two possible coefficient patterns.

- One negative coefficient is exactly Theorem B.
- One positive coefficient, after normalization, would give
  \[
  \ell_0\geq \sum_{i>0}w_i\ell_i,
  \qquad \sum_{i>0}w_i=1.
  \]

The latter is impossible for distinct metrics.

Indeed, integrate against the Liouville probability of \(X_0\). The average geodesic stretch from \(X_0\) to each \(X_i\) is at least one. Consequently the presumed inequality forces equality for the Liouville probability.

This measure has full support. The uniform contact bound of Section 2 would then imply that \(H\) vanishes on every current.

One can finish without invoking the strict equality case of average-stretch rigidity: apply the balanced crossing argument to \(-H\), now identically zero. Every pair of crossing geodesics has its cross ratio preserved in every factor. The boundary identifications are therefore Möbius, contrary to distinctness of the metrics.

For completeness, the lower bound on average stretch follows even from a volume-growth argument. A positive-measure set of geodesic directions with asymptotic stretch below \(1-\varepsilon\) would map, under the equivariant smooth quasi-isometry, annular regions of area comparable to \(e^t\) into balls of area \(O(e^{(1-\varepsilon/2)t})\). Uniform Jacobian bounds rule this out.

The two-active case is also excluded by the ordinary marked length domination rigidity, or by the same argument after balance.

Thus for triples of distinct metrics:

\[
\boxed{
\begin{aligned}
&\text{Every positive-entropy boundary contact is diagonal,}\\
&\text{and is carried by a common marked isometric subsurface.}
\end{aligned}
}
\]

The converse holds for a balanced supporting plane whenever such a subsurface exists.

## 11.5. Sharpness through twist deformations

The positive-entropy alternative really occurs.

Take a hyperbolic metric \(X_0\), a simple closed geodesic \(\alpha\), and nonzero opposite Fenchel–Nielsen twists \(X_{+t},X_{-t}\) about \(\alpha\).

Convexity of hyperbolic length along a twist deformation gives

\[
\ell_{+t}(\gamma)+\ell_{-t}(\gamma)
-2\ell_0(\gamma)\geq0
\]

for every closed curve, hence for every current.

All currents supported in the complement of \(\alpha\) satisfy equality. The complementary subsurfaces retain their marked hyperbolic structures.

Their fundamental groups are non-elementary, and their trapped flows have positive entropy.

This gives precisely the common-subsurface behavior of Theorem B. It also explains why the formulation must permit boundary identifications after cutting along a nonseparating curve.

---

# 12. Qualifications and references

The essential qualifications are these.

- The geometric classification uses the **one-negative** sign condition. With both signs occurring several times, the two complementary concavity inequalities no longer force factorwise angle equality.
- The classification concerns the **active metrics**. Inactive coordinates are unrestricted by \(H\).
- An individual ergodic positive-entropy contact need not have full support on its common core. It can be supported on a smaller invariant subset of the trapped flow.
- Uniqueness of a contact current and uniqueness of its projective length vector are different notions.
- The arguments above are intended as complete proofs of the new assertions. They have received parallel mathematical and adversarial review in this session, but they have not undergone external peer review.

The standard background results used in the proof are available in the following references.

1. F. Bonahon, *The geometry of Teichmüller space via geodesic currents*, Inventiones Mathematicae **92** (1988), 139–162. Geodesic currents, intersection and length functionals.
2. M. Brin and A. Katok, *On local entropy*, in **Geometric Dynamics**, Lecture Notes in Mathematics **1007** (1983), 30–38. Local entropy and Bowen-ball estimates.
3. R. Bowen, *Symbolic dynamics for hyperbolic flows*, American Journal of Mathematics **95** (1973), 429–460. Standard hyperbolic-flow coding framework.
4. K. Sigmund, *On dynamical systems with the specification property*, Transactions of the American Mathematical Society **190** (1974), 285–299. Periodic approximation of invariant measures.
5. G. Atkinson, *Recurrence of co-cycles and random walks*, Journal of the London Mathematical Society **13** (1976), 486–488. An alternative route to the recurrent zero-cost periods.
6. J. Birman and C. Series, *Geodesics with bounded intersection number on surfaces are sparsely distributed*, Topology **24** (1985), 217–225. The zero-entropy behavior of simple complete geodesics.
7. S. Kerckhoff, *The Nielsen realization problem*, Annals of Mathematics **117** (1983), 235–265. Convexity of length along earthquake and twist deformations.
8. J.-P. Otal and M. Peigné, *Principe variationnel et groupes kleiniens*, Duke Mathematical Journal **125** (2004), 15–44. Entropy and critical exponent of negatively curved geodesic flows.

The motivating preprints are the ones in your question, [Danciger–Guéritaud–Kassel, arXiv:2512.04684](https://arxiv.org/abs/2512.04684) and [Canary–Kim, arXiv:2609.10325](https://arxiv.org/abs/2609.10325). I have used your self-contained formulation of the problem and have not relied on unverified statements from either preprint.

---

**In summary**, the key implications are

\[
\begin{aligned}
\text{positive entropy}
&\Longrightarrow \text{conditional polynomial interpolation}\\
&\Longrightarrow \text{coefficient balance in each projective class}\\
&\Longrightarrow \text{one common class for one negative coefficient}\\
&\Longrightarrow \text{exact cross-ratio preservation at crossings}\\
&\Longrightarrow \text{common non-elementary holonomy subgroup}\\
&\Longrightarrow \text{common embedded isometric subsurface}.
\end{aligned}
\]

The proposed second variation establishes atomicity directly. The complementary-cross-ratio argument goes further by converting the same sign condition into exact geometric rigidity at every transverse crossing. That is what yields the finite subsurface classification and the zero-entropy conclusion for unique-current contacts.