# The boundary of a multi-length cone

## Conclusions

I obtain a proof of the proposed theorem, including the assertion for arbitrary finite signed sums. I also obtain a stronger subgroup statement and, for triples, a description by common marked hyperbolic subsurfaces.

There is an important qualification concerning ergodicity. **The assertion that only diagonal contacts can have positive entropy is true for ergodic contacts of triples. It is false for general invariant measures and currents.** I give a construction exhibiting the distinction below.

The principal additional argument is a rigidity lemma for a measurable, equivariant family of projective transformations. It uses information estimates in both time directions and the expansion of the adjoint action of \(\mathrm{PSL}_2(\mathbb R)\). In particular, it does not require an arithmetic hypothesis on the representations.

I have checked the two proposed routes to reconstruction. The minimal-circuit route works, and there is a shorter local inverse-function argument that avoids semialgebraic stratification altogether.

The results below are my independent derivations. This is a research proof, without an existing published reference for the principal new rigidity assertions. I specify the standard background results used and distinguish them from the conclusions proved here.

---

# 1. Statements

Let \(S\) be a closed oriented surface of genus at least two, let
\[
\Gamma=\pi_1(S),
\]
and let \(X_1,\ldots,X_d\) be marked hyperbolic metrics. Write
\[
\rho_i:\Gamma\longrightarrow\mathrm{PSL}_2(\mathbb R)
\]
for their holonomies and \(\ell_i\) for their length functionals, including their continuous linear extensions to geodesic currents.

Fix a nonzero linear functional
\[
H=\sum_{i=1}^d h_i\ell_i
\]
such that
\[
H(\gamma)\geq 0\qquad(\gamma\in\Gamma).
\tag{1}
\]
Equivalently, \(H\) is nonnegative on all geodesic currents.

Write \(I=\{i:h_i\ne0\}\).

Use any one of the metrics as reference metric \(X\). An invariant probability measure of its geodesic flow determines an oriented current. The length vector is normalized to have reference length \(1\). Write
\[
L_i=\ell_i(\mu).
\]
Contact means \(H(\mu)=0\).

All assertions about positive entropy are independent of the choice of reference metric.

## Theorem A. Balance and simultaneous subgroup rigidity

Suppose \(\mu\) is an ergodic invariant probability measure of positive entropy in contact with \(H\).

There is a partition
\[
I=C_1\sqcup\cdots\sqcup C_r
\tag{2}
\]
with the following properties.

1. For every \(a\),
   \[
   \boxed{\sum_{i\in C_a}h_i=0.}
   \tag{3}
   \]

2. For \(i,j\in C_a\),
   \[
   L_i=L_j.
   \tag{4}
   \]

3. There is a single non-elementary subgroup \(G\leq\Gamma\) such that, for every \(a\), all the restrictions
   \[
   \rho_i|_G,\qquad i\in C_a,
   \]
   are mutually conjugate in \(\mathrm{PSL}_2(\mathbb R)\).

4. Almost every lifted geodesic of the current of \(\mu\) has both endpoints in a common translate of \(\Lambda G\), the limit set of \(G\). Moreover, almost every such geodesic is recurrent in the corresponding covering surface, with the translate chosen measurably.

In particular, for every \(s>0\),
\[
\boxed{\sum_{\{i:L_i=s\}}h_i=0.}
\tag{5}
\]
Consequently
\[
\boxed{H(\mathbf 1)=\sum_i h_i=0.}
\tag{6}
\]

The partition in (2) can be finer than the partition by equal average lengths.

The following converse is useful.

## Theorem B. Characterization of positive-entropy faces

A supporting face defined by (1) carries a positive-entropy invariant measure if and only if there are a partition of the active indices into blocks of coefficient sum zero and a non-elementary subgroup of \(\Gamma\) on which the representations in each block are mutually conjugate.

Equivalently, one can require such a subgroup to be free of rank two.

In that case the face contains the length vectors of all elements of that subgroup.

This gives a stronger obstruction than the single equation \(H(\mathbf1)=0\).

## Theorem C. One negative coefficient

Suppose, after normalization and renumbering of the active indices, that
\[
H=\sum_{i=1}^m a_i\ell_i-\ell_0,\qquad
a_i>0,\qquad \sum_i a_i=1.
\tag{7}
\]
Then the contact geodesics admit the following description.

There is a finite collection of compact marked hyperbolic subsurfaces with geodesic boundary which are isometric in all the active metrics. Their interiors embed disjointly in each surface. Boundary components are allowed to be identified when the surface is reglued.

Every contact current is carried by these subsurfaces and a remaining geodesic lamination. Conversely, every current carried by this union is a contact current.

In particular, every ergodic positive-entropy contact is carried by one of the common subsurfaces.

The subsurface assertion here has the usual cut-surface interpretation. Requiring the maps of the closed subsurfaces to be injective even at their boundary would be unnecessarily restrictive.

## Corollary D. Triples

For three distinct marked hyperbolic metrics, a positive-entropy ergodic boundary contact has
\[
L_1=L_2=L_3.
\]

Its supporting functional, up to positive rescaling and permutation, is
\[
s\ell_1+(1-s)\ell_2-\ell_3,\qquad 0<s<1.
\tag{8}
\]

The measure is carried by a common isometric subsurface of the three metrics.

Conversely, if (8) is nonnegative on all currents and the metrics agree on a common subsurface of negative Euler characteristic, there is a positive-entropy ergodic contact.

---

# 2. Geometric preparation

I will avoid dependence on the analytic regularity of Markov section boundaries. A finite measurable coding by sufficiently small sets, at a fixed time step, suffices.

The standard background used below consists of the ergodic theorem, Shannon–McMillan–Breiman and its conditional version, existence of regular conditional probabilities on standard Borel spaces, Lusin's theorem, the elementary geometry of hyperbolic quasi-geodesics, and the usual correspondence between currents and invariant measures. I give the specific coding, entropy, and geometric arguments needed in the proof.

## 2.1. Length cocycles

Let \(g^t\) denote the reference geodesic flow on \(T^1X\).

For each \(i\), choose an equivariant lift of a smooth marking
\[
D_i:\mathbb H^2\longrightarrow\mathbb H_i^2.
\]
It is bilipschitz, with a constant depending on \(i\). Its boundary extension is the equivariant homeomorphism
\[
\xi_i:\partial\mathbb H^2\longrightarrow\partial\mathbb H_i^2.
\]
These boundary homeomorphisms and their inverses are Hölder in visual metrics. This also follows directly from the quasi-isometry inequality for Gromov products.

For a lifted unit vector with basepoint \(x\), endpoints \(p,f\), and reference geodesic \(x_t\), put
\[
b_i(v,t)=\beta_{\xi_i(f)}(D_i x,D_i x_t),
\]
where the sign of the Busemann cocycle is positive in the forward direction.

This is a continuous additive cocycle on the compact quotient. Uniform tracking of quasi-geodesics gives constants \(c,C>0\), uniform over the finite tuple, such that
\[
ct-C\le b_i(v,t)\le Ct+C,\qquad t\ge0.
\tag{9}
\]

Here and below, changing the constants in an exponential estimate has no effect on the argument.

Choose \(R\) sufficiently large that
\[
r_i(v)=R^{-1}b_i(v,R)>0
\]
everywhere. Set
\[
s_i(v,t)=\int_0^t r_i(g^u v)\,du.
\]

These cocycles are cohomologous to \(b_i\) through a continuous bounded transfer. Indeed, on each lifted geodesic let
\[
q_i(t)=\beta_{\xi_i(f)}(o_i,D_i x_t).
\]
The averaged position
\[
\overline q_i(t)=R^{-1}\int_0^R q_i(t+u)\,du
\]
has derivative \(r_i(g^t v)\), and \(\overline q_i(t)-q_i(t)\) is uniformly bounded.

This averaged position gives an equivariant orbit equivalence with the \(i\)-th geodesic flow. The geodesic with endpoints \(\xi_i(p),\xi_i(f)\) is parametrized by \(\overline q_i(t)\). The parametrization is strictly increasing and onto by (9).

In endpoint and time coordinates an invariant measure is the product of a transverse current and Lebesgue measure along the geodesic. Changing to the averaged position multiplies the time differential by \(r_i(v)\). Consequently
\[
L_i=\int r_i\,d\mu,
\qquad
\int s_i(v,t)\,d\mu=tL_i.
\tag{10}
\]

This justifies using the actual current lengths as the exponents below.

## 2.2. Frames and exact diagonalization

Choose a bounded Borel system of lifts of the reference vectors to \(T^1\mathbb H^2\). Its image has compact closure.

Let \(G_i(v)\in\mathrm{PSL}_2(\mathbb R)\) be the frame taking the vertical geodesic with endpoints \(0,\infty\) to the \(i\)-th lifted geodesic at the averaged position just constructed.

The frames range over a relatively compact set.

If the deck displacement from the lift of \(v\) to that of \(g^t v\) is \(\gamma\), so that
\[
g^t\widetilde v=\gamma\widetilde{g^t v},
\]
then
\[
\rho_i(\gamma)
 =
 G_i(v)
 \begin{pmatrix}
 e^{s_i(v,t)/2}&0\\
 0&e^{-s_i(v,t)/2}
 \end{pmatrix}
 G_i(g^t v)^{-1}.
\tag{11}
\]

In particular, the change of endpoint coordinates under the shift, using these frames, is exactly multiplication by \(e^{-s_i(v,t)}\) in the affine coordinate with actual past \(0\) and future \(\infty\).

This identity is one reason it is unnecessary to differentiate any of the boundary conjugacies.

---

# 3. Calibration and the cross-ratio inequality

Write
\[
b(v,t)=\sum_i h_i s_i(v,t).
\]

We first prove a useful uniform version of calibration.

## Lemma 3.1. Uniform lower bound and contact support

There is a constant \(C_H\) such that
\[
b(v,t)\ge -C_H
\qquad(v\in T^1X,\ t\ge0).
\tag{12}
\]

If \(\mu\) is a contact measure, then
\[
|b(v,t)|\le C_H
\qquad(v\in\operatorname{supp}\mu,\ t\ge0),
\tag{13}
\]
after increasing \(C_H\) if necessary.

These bounds hold on the closed union of the supports of all contact measures.

### Proof

For a long orbit segment with deck displacement \(\gamma\), (11) gives
\[
2\log\|\rho_i(\gamma)\|=s_i(v,t)+O(1).
\]

There is a fixed finite set \(K\subset\Gamma\) such that one can choose \(k\in K\) with
\[
\ell_i(\gamma k)=2\log\|\rho_i(\gamma)\|+O(1)
\quad\text{simultaneously for all }i.
\tag{14}
\]

Here is the compactness argument for this assertion.

If it failed for increasingly long segments, take converging initial and terminal frames in (11). The normalized matrices converge, up to signs, to rank-one matrices. The limiting image lines and kernel lines in all factors correspond under the boundary conjugacies to one reference forward endpoint and one reference backward endpoint. It suffices to choose \(k\) which does not take the first of these reference endpoints to the second.

For example, the identity and two hyperbolic elements without a common fixed point give such a finite choice. Compactness gives a uniform positive lower bound on at least one of the corresponding normalized absolute traces in every factor simultaneously.

The translation-length formula in terms of the absolute trace proves (14).

Now (1) gives (12). Bounded times are handled by compactness.

Define the bounded measurable function
\[
u(v)=\inf_{t\ge0}b(v,t).
\]
The infimum can be taken over rational times. Additivity implies
\[
b(v,t)\ge u(v)-u(g^t v).
\]
For a contact measure both sides have integral zero. Hence equality holds almost everywhere for each fixed \(t\).

Since \(u\) is bounded, continuity of \(b(\cdot,t)\) gives the uniform bound on the support, first for rational \(t\), then for all \(t\).

The same constant works for every contact measure. This proves the last assertion. \(\square\)

Let \(\mathcal B\) denote this closed union of supports. Every invariant measure supported on \(\mathcal B\) is a contact measure, by integrating (13) and dividing by \(t\).

This observation will be important for the subsurface conclusion.

## Lemma 3.2. Returns of asymptotically zero cost

For almost every vector of an ergodic contact measure there exist arbitrarily long positive and negative returns to the vector for which the signed cocycle tends to zero.

The returns can also be required to converge in any given bounded measurable choice of frames.

### Proof

Take an ergodic time step \(T=g^\tau\). Such a \(\tau>0\) exists, since the exceptional times for an ergodic flow on a separable probability space are contained in the countable collection determined by its nonzero eigenfrequencies.

One can use ordinary recurrence to the joint measurable data consisting of the vector, its frame choices and the bounded transfer \(u\) of Lemma 3.1.

On a common full-measure set,
\[
b(v,n\tau)=u(v)-u(T^n v)
\]
for every integer \(n\). Recurrence in a countable separating family of neighborhoods of these data gives the desired sequences.

Alternatively, the return assertion follows directly from zero-mean recurrence of a real-valued additive cocycle. The bounded transfer here supplies a particularly simple proof. \(\square\)

## Lemma 3.3. Cross-ratio inequality

Let \((p,f)\) and \((q,g)\) be any two oriented lifted geodesics in \(\mathcal B\). Use subscripts for their images in the different boundary circles.

Whenever the denominators and numerators below are nonzero,
\[
\boxed{
\sum_i h_i\log
\left|
\frac{[g_i,p_i][f_i,q_i]}
     {[f_i,p_i][g_i,q_i]}
\right|\ge0.
}
\tag{15}
\]
Here \([x,y]\) denotes the determinant of homogeneous representatives of two projective points.

Either geodesic can be reversed.

### Proof

First use return sequences from Lemma 3.2 for two typical vectors.

For the first sequence, write \(A_{i,n}=\rho_i(\gamma_n)\). Formula (11) and convergence of the returning frames imply
\[
e^{-s_i(v,n\tau)/2}A_{i,n}\longrightarrow P_{f_i,p_i},
\]
up to harmless lift signs, where \(P_{f,p}\) is the rank-one projector with image \(f\), kernel \(p\), and trace \(1\).

In particular,
\[
\ell_i(\gamma_n)=s_i(v,n\tau)+o(1).
\]
Thus \(H(\gamma_n)\to0\).

The second return sequence gives the projector \(P_{g_i,q_i}\).

For independently diverging indices of the two sequences,
\[
\begin{split}
\ell_i(\gamma_n\eta_m)
 -\ell_i(\gamma_n)-\ell_i(\eta_m)
&\longrightarrow
2\log|\operatorname{tr}(P_{f_i,p_i}P_{g_i,q_i})|\\
&=
2\log\left|
\frac{[g_i,p_i][f_i,q_i]}
{[f_i,p_i][g_i,q_i]}
\right|.
\end{split}
\]
The hypothesis of nonzero numerator ensures the trace asymptotic is valid.

Apply (1) to \(\gamma_n\eta_m\), subtract the two costs tending to zero, and divide by \(2\).

Typical vectors of the ergodic components are dense in the support of any invariant measure. Independent approximation and continuity give the assertion on the closed union \(\mathcal B\).

Reversal preserves length and the contact condition. \(\square\)

In finite affine coordinates, the expression in (15) is
\[
\log\left|
\frac{(g_i-p_i)(f_i-q_i)}
     {(f_i-p_i)(g_i-q_i)}
\right|.
\tag{16}
\]

In particular if \(g_i=f_i+\delta_i\), and the pasts stay in a compact region away from the futures, it equals
\[
\delta_i\left(\frac1{q_i-f_i}-\frac1{p_i-f_i}\right)
+O(\delta_i^2).
\tag{17}
\]

The sign and the freedom to choose the two pasts independently will both matter.

---

# 4. A finite coding with the required entropy estimates

We now fix a positive-entropy ergodic contact measure \(\mu\).

Take the ergodic time step \(T=g^\tau\) as above, and put
\[
h_\mu(T)=\tau h_\mu(g^1)>0.
\]

Choose a finite partition into sufficiently small sets, with boundaries of measure zero, of positive partition entropy. This is possible by approximating a finite positive-entropy partition by sufficiently fine partitions into small metric sets.

Each atom admits a bounded local lift. The sets can be chosen sufficiently small that the deck displacement from one local lift to the next is determined by the pair of successive atoms.

Indeed, continuity of the time-\(\tau\) map and the uniform injectivity radius imply uniqueness of this deck displacement upon sufficiently fine subdivision.

Use the pairs of successive atoms as symbols, if necessary. Denote the resulting stationary ergodic finite-alphabet process by
\[
(Z_j)_{j\in\mathbb Z}.
\]

Write
\[
P=Z_{(-\infty,0)},\qquad F=Z_{[0,\infty)}.
\]
The convention with edge symbols ensures both determine the local lift at time zero.

Let its entropy rate be \(h>0\), and let \(H_n\) be the entropy of a block of \(n\) consecutive symbols.

## 4.1. Endpoint accuracy

There are constants \(c,C>0\) with the following properties.

* The first \(n\) future symbols determine every \(f_i\) to accuracy \(Ce^{-cn}\).
* The first \(n\) backward symbols determine every \(p_i\) to accuracy \(Ce^{-cn}\).

To see this in the reference surface, common words give geodesic segments whose initial and terminal lifts have uniformly bounded distance. Hyperbolic divergence bounds the difference of forward directions by \(Ce^{-\tau n}\). The backward version is identical.

One can transfer these estimates by the boundary Hölder maps. One can also use (11).

In particular \(f_i\) is \(F\)-measurable and \(p_i\) is \(P\)-measurable.

The countable symbolic coding need not be injective. No finite-to-one Markov coding assertion is needed.

## 4.2. Small-ball estimates

We need the following slightly stronger form of positive dimension.

### Lemma 4.1

For every \(a>0\) and every \(\varepsilon>0\), there are \(b>0\) and a measurable set of measure exceeding \(1-\varepsilon\) such that, for all sufficiently large \(n\),
\[
\mu\{v\text{ in this set}:f_i(v)\in J\}\le e^{-bn}
\tag{18}
\]
for every arc \(J\) of diameter at most \(e^{-an}\).

The same holds for \(p_i\).

The corresponding conditional past law given \(F\) is non-atomic almost surely. The conditional future law given \(P\) is also non-atomic almost surely.

### Proof

First work on the reference circle.

For a small \(\delta>0\), choose a neighborhood of the partition boundaries of measure less than \(\delta\). Outside it, sufficiently close points lie in the same partition atom.

By the ergodic theorem and Shannon–McMillan–Breiman, on a set of measure arbitrarily close to one, uniformly for all sufficiently large \(m\),

* at most \(2\delta m\) visits are to this neighborhood;
* every observed \(m\)-name has probability at most \(e^{-hm/2}\).

Split the bounded initial lift region into finitely many sufficiently small pieces.

Two initial vectors in the same such piece with forward endpoints within \(e^{-an}\) remain sufficiently close up to time \(m\tau\), provided \(m=\lfloor c_0n\rfloor\) and \(c_0>0\) is sufficiently small.

For completeness, first replace one of the two vectors by the vector with the other forward endpoint and the same basepoint. The initial error is \(O(e^{-an})\), and its forward error through time \(m\tau\) is \(O(e^{m\tau-an})\). The remaining two vectors have common forward endpoint. Their forward trajectories stay uniformly close when the initial lifted vectors are close. This follows immediately by putting that endpoint at infinity in the upper half-plane.

Therefore the \(m\)-names of the good vectors with endpoints in the given arc, in one lift piece, differ in at most \(4\delta m\) places.

If the alphabet has size \(D\), the number of such names is bounded by
\[
\sum_{j\le4\delta m}\binom mjD^j
\le \exp\big(m(H_{\rm bin}(4\delta)+4\delta\log D+o(1))\big).
\]
Choose \(\delta\) to make this exponent less than \(hm/4\).

Summing the probabilities of the names proves (18). The inverse Hölder estimate transfers it to each target circle.

For the conditional assertion, apply the same argument backward using conditional Shannon–McMillan–Breiman:
\[
-\frac1m\log\Pr(Z_{[-m,0)}\mid F)\longrightarrow h
\quad\text{almost surely}.
\tag{19}
\]
This particular conditional theorem follows by the chain rule from Birkhoff applied to the one-symbol information conditioned on the infinite future.

On each sufficiently good set, the conditional mass of a specified backward endpoint is bounded by an exponentially decreasing quantity, by the same name-counting argument. Exhaust the probability space by such sets and disintegrate over \(F\).

This proves the conditional non-atomicity. Reverse time for the other assertion. \(\square\)

In particular, any random variable from which a future endpoint can be recovered locally Lipschitzly on a positive-measure set must carry a positive amount of information at exponential precision. We make this precise next.

## 4.3. Past–future information

For the past block \(B_n=Z_{[-n,0)}\), stationarity and the chain rule give
\[
H(B_n\mid F)=nh.
\]
Consequently
\[
I(F;B_n)=H_n-nh=o(n).
\tag{20}
\]

If \(B_n^{(1)},\ldots,B_n^{(k)}\) are sampled independently conditionally on \(F\), then
\[
\begin{split}
I(F;B_n^{(1)},\ldots,B_n^{(k)})
&=H(B_n^{(1)},\ldots,B_n^{(k)})
   -\sum_{j=1}^k H(B_n^{(j)}\mid F)\\
&\le k(H_n-nh)=o(n).
\end{split}
\tag{21}
\]

Here \(k\) is fixed while \(n\) tends to infinity. We will choose \(k\) according to an error tolerance before taking that limit.

The following consequence will be used repeatedly. If a bounded finite-dimensional random variable \(Y\) satisfies
\[
H(Q_nY)=o(n),
\tag{22}
\]
where \(Q_n\) is quantization in cubes of side \(e^{-n}\), then, for every \(\eta,\delta>0\), its law, outside a set of mass less than \(\delta\), is covered by at most \(e^{\eta n}\) cubes of that size for all large \(n\).

Indeed, the total probability of cells of mass less than \(e^{-\eta n}\) is bounded by \(H(Q_nY)/(\eta n)\).

The same conclusion at any fixed exponential precision \(e^{-Nn}\) follows by replacing the index \(n\). Restrictions to a fixed positive-probability event preserve this conclusion, as do locally Lipschitz transformations on compact pieces.

This is the only meaning of zero information dimension needed below.

---

# 5. Conservation of the conditional Segre spans

This step must use conditional **linear spans**, rather than an unsupported assertion that the conditional supports themselves transform onto one another.

For a nonempty subset \(J\subset I\), set
\[
V_J=\bigotimes_{i\in J}\mathbb R^2.
\]
For projective points \(x_i\), write
\[
\sigma_J(x)=\bigotimes_{i\in J}x_i
\]
using any nonzero homogeneous representatives. Its projective line is well-defined.

Let \(\lambda_F\) be the conditional distribution of the past endpoint tuple given the future \(F\). Define
\[
E_J(F)=
\operatorname{span}\{\sigma_J(p):p\in\operatorname{supp}\lambda_F\}
\subset V_J.
\tag{23}
\]

These subspaces are measurable. For example, take unit representatives locally and form the conditional second-moment matrix of the Segre vectors. Its range is precisely the span in (23).

Let \(\gamma\) be the forward deck step at time zero. Conditioning the past at the shifted future \(TF\) allows all possible predecessor symbols. One of the resulting conditional distributions is the pushforward of \(\lambda_F\) by
\[
p_i\longmapsto\rho_i(\gamma)^{-1}p_i.
\]

The predecessor under consideration has positive conditional probability for almost every actual trajectory. This follows from the finite-symbol conditional probability identity.

It follows that
\[
\left(\bigotimes_{i\in J}\rho_i(\gamma)^{-1}\right)
E_J(F)\ \subseteq\ E_J(TF)
\quad\text{almost surely}.
\tag{24}
\]

Therefore
\[
\dim E_J(F)\le\dim E_J(TF).
\]
Both sides have the same distribution and are bounded integers. Equality follows almost surely. In (24) the inclusion is thus equality.

Ergodicity now gives a deterministic dimension for each \(J\).

We can and do take a common invariant set of full measure on which these assertions hold simultaneously for all \(J\).

This proves the required conservation of dimension. It does not assert equality of the conditional probability laws.

---

# 6. Diagonal dilations and affine spans

Fix \(J\) temporarily.

At an actual vector \(v\), change basis in each factor by its frame \(G_i(v)\). Let \(\widehat E_J(v)\) be \(E_J(F)\) in these bases.

In the resulting affine projective coordinates the actual past is \(0\), and the future is \(\infty\). By (11) and (24),
\[
\widehat E_J(Tv)=
\left(\bigotimes_{i\in J}
\begin{pmatrix}e^{-s_i(v,\tau)}&0\\0&1\end{pmatrix}\right)
\widehat E_J(v).
\tag{25}
\]
Individual scalar factors in the tensor action do not affect the subspace.

## 6.1. The Plücker argument

Let \(r=\dim E_J\). In the standard exterior-power coordinates on \(\bigwedge^r V_J\), the transformation in (25) is diagonal. Each diagonal entry is of the form
\[
\exp\left(-\sum_i m_i s_i(v,\tau)\right)
\]
for a fixed nonnegative integer weight vector \(m\).

The zero or nonzero pattern of the Plücker coordinates is invariant, hence constant almost everywhere.

Take two nonzero Plücker coordinates with weights \(m,m'\). Their absolute ratio \(R(v)\) obeys
\[
\log R(T^n v)-\log R(v)
=-\sum_i(m_i-m_i')s_i(v,n\tau).
\]

The left side divided by \(n\) tends to zero in probability. This requires no integrability of \(\log R\), since \(\log R(T^n v)\) has the fixed distribution of a finite random variable.

By (10) and Birkhoff the right side divided by \(n\) tends almost surely to
\[
-\tau\sum_i(m_i-m_i')L_i.
\]
Consequently every two nonzero coordinates have the same mean weight.

It follows that \(\widehat E_J(v)\) is invariant under the entire group of coordinate dilations
\[
(z_i)_{i\in J}\longmapsto(t^{L_i}z_i)_{i\in J},
\qquad t>0.
\tag{26}
\]
Indeed its Plücker line is fixed by these dilations.

This establishes an exact invariance from the stationary cocycle. Merely knowing the Lyapunov exponents without recurrence of the subspace would not establish it.

## 6.2. Returning to fixed charts

For a given future choose finite projective coordinates with its endpoints \(f_i\) finite and the past support avoiding them. One may work on countably many local pieces of the future space. The endpoint separation for bounded initial lifts guarantees that the relevant projective charts can be kept away from their poles locally.

Use
\[
y_i(x)=\frac1{x_i-f_i}.
\tag{27}
\]

The change between the coordinate of the preceding subsection and (27) is an affine map in each coordinate. This is because both coordinates have the same point at infinity.

The dilation (26), expressed in the fixed \(y\)-coordinates and centered at the actual past \(u=y(p)\), is
\[
D_{u,t}(y)_i=u_i+t^{L_i}(y_i-u_i).
\tag{28}
\]

Disintegrating the almost-sure assertion over \(F\) shows that for almost every \(F\), the transformed Segre span is invariant under (28) for a full conditional measure of centers. Such centers are dense in the conditional support. Invariance extends to all support centers by continuity.

This verifies the chart issue. There is no assertion that the original charts stay constant under the dynamics. The invariant statement is made in moving frames, and only afterward transferred to one fixed chart for a fixed future.

## 6.3. The affine-span lemma

Let \(K\subset\mathbb R^J\) be the conditional past support in the \(y\)-coordinates, and let \(A=\operatorname{aff}K\).

Denote the Segre preimage of the transformed span in this finite chart by \(Z\).

I claim
\[
\boxed{Z=A.}
\tag{29}
\]

Indeed, for \(u,v\in K\), composing \(D_{u,t}\) with \(D_{v,t}^{-1}\) gives translation by
\[
((1-t^{L_i})(u_i-v_i))_i.
\]
Both maps preserve \(Z\). Sending \(t\downarrow0\), using \(L_i>0\) and closedness on the finite chart, shows that translation by \(u-v\) preserves \(Z\).

Thus all integer translates by such differences preserve \(Z\). Each equation defining \(Z\) is a multiaffine polynomial, because it comes from a linear form on the tensor product. Its restriction to any of these translation lines is a polynomial vanishing at all integers, hence identically.

All real translations in the span of the differences therefore preserve \(Z\). Since \(K\subset Z\), this proves \(A\subset Z\).

Conversely every affine equation of \(A\) is itself multiaffine. It vanishes on \(K\) and thus annihilates its Segre span. Hence \(Z\subset A\).

This proves (29).

In particular, if a coordinate projection of \(A\) is the whole corresponding affine space, the Segre span for that projection is full. The converse holds as well.

No coordinate is constant on \(A\), by conditional non-atomicity and the boundary homeomorphisms.

Finally, if two coordinate functions on \(A\) have proportional nonzero linear parts, invariance under (26) implies
\[
L_i=L_j.
\tag{30}
\]

---

# 7. The Segre spans carry zero information dimension

For every fixed \(J\) we claim that the orthogonal projection matrix of \(E_J(F)\), using any fixed Euclidean inner product on \(V_J\), satisfies (22).

Fix \(\delta>0\).

Draw \(k\) independent pasts conditionally on \(F\). Their infinite Segre vectors span \(E_J(F)\) almost surely as \(k\to\infty\).

To justify this last assertion, for almost every \(F\) the conditional support spans its deterministic-dimensional space. If a finite sample spans a proper subspace, the conditional distribution has positive mass outside that subspace. Independent sampling eventually increases the dimension. Repeating at most \(\dim E_J\) times gives the claim.

Choose a fixed \(k\) such that with probability greater than \(1-\delta\) the sample spans \(E_J(F)\).

By compact exhaustion, there is \(\epsilon>0\) such that with probability greater than \(1-2\delta\) some \(r\) of the sampled normalized columns have Gram determinant at least \(\epsilon\), where \(r=\dim E_J\).

Their length-\(m\) past prefixes determine these columns, up to choices of signs, to error \(Ce^{-cm}\). Signs do not affect the projection.

Choose the approximate \(r\)-tuple of largest Gram determinant. On the good event, for all large \(m\) its exact columns have Gram determinant at least \(\epsilon/2\). The usual formula
\[
U(U^{\mathsf T}U)^{-1}U^{\mathsf T}
\]
for the projection to the column span shows that the recovered projection matrix differs from the true projection by at most \(C_\epsilon e^{-cm}\).

Take \(m=\lceil Kn\rceil\) with a sufficiently large fixed \(K\).

Let \(D_J\) be the number of entries in the projection matrix. The conditional entropy of its \(e^{-n}\)-quantization given the sampled blocks is at most
\[
O_{D_J}(1)+2\delta D_J(n+O(1)).
\]
This follows by recording the good-event flag, using a bounded number of neighboring cells on success and the total number of possible cells on failure.

The mutual information of the quantized projection with the blocks is bounded by (21), because the projection is \(F\)-measurable.

Therefore
\[
H(Q_nE_J)\le o(n)+O(1)+2\delta D_J(n+O(1)).
\]
First let \(n\to\infty\) and then \(\delta\downarrow0\).

We obtain
\[
\boxed{H(Q_nE_J)=o(n).}
\tag{31}
\]

There are finitely many subsets \(J\). Their joint quantization also has entropy \(o(n)\).

The argument works at arbitrary fixed exponential precision. In particular, no independence of the future and past themselves has been used.

---

# 8. Reconstruction and exclusion of higher circuits

Here is a direct replacement for the semialgebraic reconstruction step.

The coordinate linear parts on \(A\) determine a linear matroid. Its independent subsets are deterministic almost surely, by the dimension assertions for all projected Segre spans and (29).

A circuit is a minimal dependent subset.

There are no singleton circuits. Suppose \(J\) is a circuit of size \(k\ge2\). Its projection is an affine hyperplane
\[
a_0+\sum_{i\in J}a_i y_i=0,\qquad a_i\ne0.
\tag{32}
\]

Every multiaffine polynomial vanishing on this full hyperplane is a scalar multiple of its equation. Indeed it is divisible by the defining linear polynomial, and degree in each individual variable shows that the quotient is constant.

Consequently the corresponding Segre span has codimension one.

Return to the original \(p\)-coordinates. Its unique equation, up to scale, is
\[
Q(p)=a_0\prod_{i\in J}(p_i-f_i)
+\sum_{i\in J}a_i\prod_{j\in J\setminus\{i\}}(p_j-f_j).
\tag{33}
\]

Thus the coefficients of the projective polynomial \(Q\) are determined by \(E_J(F)\).

Choose a local normalization of this polynomial. Let \(q_\varnothing,q_i,q_{ij}\) be respectively the coefficients of the monomials missing no variable, missing \(i\), and missing \(i,j\).

Expansion gives
\[
q_\varnothing=a_0,\qquad
q_i=a_i-a_0 f_i,
\]
and
\[
q_{ij}=a_0 f_i f_j-a_i f_j-a_j f_i.
\]
In particular,
\[
q_{ij}+q_i f_j+q_j f_i+q_\varnothing f_i f_j=0
\qquad(i\ne j).
\tag{34}
\]

Treat the coefficients as parameters and the \(f_i\) as unknowns.

The row of the Jacobian of (34) associated with \(i,j\) has nonzero entries \(a_j,a_i\) in columns \(i,j\).

A vector \(v\) in its kernel satisfies
\[
\frac{v_i}{a_i}+\frac{v_j}{a_j}=0
\qquad(i\ne j).
\]

For \(k\ge3\) this forces \(v=0\), by using any three distinct indices. Hence this Jacobian has full column rank.

The inverse function theorem applied to a nonsingular collection of \(k\) equations now gives a locally smooth reconstruction of the future endpoints from \(Q\), and hence from \(E_J\).

Take countably many such local neighborhoods, subdividing also into compact pieces on which the reconstruction is Lipschitz. Some piece has positive measure.

This contradicts (31) and Lemma 4.1. To see the contradiction explicitly, at precision \(e^{-n}\) the span is covered, outside arbitrarily small exceptional mass, by \(e^{o(n)}\) cells. Their future-endpoint images lie in \(e^{o(n)}\) intervals of length \(O(e^{-n})\). The restricted small-ball estimate bounds their total good mass by \(e^{o(n)-bn}\).

We conclude that every circuit has size two.

## Consequence

Partition the active indices by proportionality of their coordinate linear parts on \(A\). Choose one representative from each class. These representatives are linearly independent, since a dependence would contain a circuit with at least three distinct directions.

Therefore projection to the representative coordinates identifies \(A\) with their entire affine space. The only equations of \(A\) are the pairwise affine relations within the classes.

These classes are deterministic, by the circuit criterion. By (30) their exponents are equal within each class.

This proves the algebraic part of the proposed argument.

### Comment on the suggested quadratic proof

The alternative argument using squares of linear parts on a minimal circuit is valid algebraically. If \(u_1,\ldots,u_{k-1}\) are independent and
\[
u_k=\sum_{j<k}c_j u_j,\qquad c_j\ne0,
\]
then a linear relation among the \(u_i^2\) has zero coefficient on \(u_k^2\), by considering any mixed term \(u_j u_l\). The remaining coefficients then vanish.

The inverse-function proof above avoids all second-order transfer and uniform remainder estimates.

---

# 9. The projective maps and their measurability

For each class \(C\), choose a representative \(b(C)\).

For \(i\in C\), the affine relation between \(y_i\) and \(y_b\) defines a projective transformation
\[
M_i(F):\mathbb P_b^1\longrightarrow\mathbb P_i^1
\]
such that
\[
M_i(F)f_b=f_i,\qquad M_i(F)p_b=p_i
\quad\text{for }\lambda_F\text{-almost every }p.
\tag{35}
\]
Take \(M_b=\mathrm{id}\).

The maps are orientation preserving. On at least three distinct past points they agree with the orientation-preserving boundary identification between the marked surfaces.

Each \(M_i\) is determined by the codimension-one span \(E_{\{b,i\}}\). Its graph is exactly the nondegenerate bilinear projective equation corresponding to that span.

Thus the tuple
\[
M=(M_i)_{i\in I}
\]
is \(F\)-measurable and has zero information dimension, in compact projective matrix coordinates:
\[
H(Q_n M)=o(n).
\tag{36}
\]

The change of lifts and the uniqueness of the projective map imply the equivariance equation
\[
M_i(Tv)=\rho_i(\gamma)^{-1}M_i(v)\rho_b(\gamma),
\tag{37}
\]
where \(\gamma\) is the one-step deck displacement.

## Lemma 9.1. The tuple \(M\) is also past-measurable

### Proof

Sample two futures independently conditionally on the same past \(P\). Denote the resulting projective tuples by \(M,M'\).

For any component in which they differ, (35) implies
\[
M_i(p_b)=M'_i(p_b).
\tag{38}
\]
Thus \(p_b\) is a projective root of a nonzero quadratic form determined by \(M_i,M'_i\).

Suppose the event of a difference has positive measure. Restrict to a positive-measure subset on which both maps lie in fixed compact coordinate pieces and their projective distance is bounded below.

On this subset the coefficient norm of the quadratic in (38) is bounded below.

A useful elementary fact is that the sublevel set of a real homogeneous quadratic of coefficient norm bounded below on the projective circle, at tolerance \(\epsilon\), is covered by a bounded number of arcs of length \(O(\sqrt\epsilon)\).

For instance, if it contained three points separated by an appropriately large multiple of \(\sqrt\epsilon\), interpolation of a degree-two polynomial in a fixed finite chart would contradict the coefficient bound. Finitely many charts suffice.

By (36), each of \(M,M'\) can, with arbitrarily small loss of probability, be covered by \(e^{o(n)}\) cells of diameter \(e^{-n}\). No independence of their unconditional laws is required to cover the pair by the product cells.

The possible \(p_b\) values on each such pair of cells lie in a bounded number of arcs of diameter \(O(e^{-n/2})\).

This contradicts the past endpoint estimate of Lemma 4.1.

It follows that conditional independent copies of \(M\) given \(P\) coincide almost surely. A probability law with this property is a point mass. Regular conditional probabilities therefore give past measurability. \(\square\)

Up to this point the argument already supplies the ingredients for the proposed close-future comparison. We can obtain a stronger conclusion before making that comparison.

---

# 10. Countability rigidity for the projective tuple

This is the additional rigidity argument.

## Lemma 10.1

Suppose a measurable tuple \(M\) of orientation-preserving projective maps satisfies (37) and is measurable with respect to both \(P\) and \(F\). Under the positive-entropy hypotheses above, its law is supported on a single countable \(\Gamma\)-orbit.

### Proof

Write \(\nu\) for its distribution. Use a bounded metric on the projective matrix spaces, for example the metric inherited from normalized projective matrix coordinates. On compact subsets this is equivalent to the usual smooth metrics.

The set of atoms of \(\nu\) is countable. Its saturation by the countable group action is countable and invariant. Ergodicity shows that either the law is non-atomic or it is supported on a single countable orbit.

We exclude the non-atomic alternative.

### Step 1. A long word has little information about the initial tuple

For a forward word \(W\) of length \(n\), past measurability and data processing give
\[
I(M;W)\le I(P;W)=H_n-nh=o(n).
\tag{39}
\]
The same bound holds for a backward word by future measurability.

Use the likelihood ratio
\[
D(m,w)=\frac{\Pr(W=w\mid M=m)}{\Pr(W=w)}.
\]
Under the joint law of \(M,W\),
\[
\mathbb E\log D=I(M;W).
\]
The expectation of the negative part of \(\log D\) is at most \(1/e\), since \(x\log(1/x)\le1/e\) on \([0,1]\), integrated against the product probability measure.

It follows that, for every fixed \(\eta>0\),
\[
\Pr(D(M,W)>e^{\eta n})=o(1).
\tag{40}
\]
This holds for either choice of time direction.

### Step 2. Local mass scales

Fix a small constant \(\epsilon>0\), to be chosen below. For \(\nu\)-almost every \(m\) set
\[
r_n(m)=\min\{r\ge0:\nu(B(m,2^{-r}))\le e^{-\epsilon n}\}.
\tag{41}
\]
Non-atomicity ensures finiteness.

Let \(M_n\) be the tuple after a word of length \(n\) in one of the two time directions.

For at least one direction,
\[
\Pr(r_n(M_n)\ge r_n(M))\ge\tfrac12.
\tag{42}
\]
Indeed, the probability of the reverse inequality for forward time is, after shifting the stationary process, bounded by the probability of the displayed inequality for backward time.

Choose that direction separately for each \(n\).

Fix a compact set \(K\) in the tuple space with \(\nu(K)>0.99\). For large \(n\), the depths on \(K\) are at least one. To see this, finitely cover \(K\cap\operatorname{supp}\nu\) by balls of radius less than \(1/2\) with positive mass.

The event
\[
M,M_n\in K,\quad r_n(M_n)\ge r_n(M),\quad
D(M,W)\le e^{\eta n}
\tag{43}
\]
therefore has probability at least \(0.45\) for large \(n\).

### Step 3. Two possible initial tuples for the same word

Sample \(W\) with its marginal distribution, then \(M,M'\) independently with the conditional law given \(W\).

The probability that both satisfy (43) is bounded below by a fixed positive constant, by Jensen's inequality.

Write
\[
r=r_n(M),\qquad r'=r_n(M'),\qquad s=\min(r,r').
\]

Except on an event of probability tending to zero, the good pairs satisfy
\[
d(M,M')\ge 2^{-s}.
\tag{44}
\]

Here is the estimate. If \(r\le r'\) and the separation fails, \(M'\) belongs to the ball with center \(M\) and radius \(2^{-r}\), whose \(\nu\)-mass is at most \(e^{-\epsilon n}\). On the likelihood-good event the conditional density of \(M'\) given \(W\) is at most \(e^{\eta n}\) times its marginal measure. Integrating over \(M,W\) gives a bound \(e^{(\eta-\epsilon)n}\). The other ordering gives the same bound.

Choose \(\eta<\epsilon\).

For the target tuples \(M_n,M'_n\), their respective depths are at least \(s\). Consequently the balls of radius \(2^{1-s}\) about them each have marginal mass greater than \(e^{-\epsilon n}\).

For fixed \(s\), all such target points in \(K\) can be covered by at most \(e^{\epsilon n}\) balls of radius \(2^{2-s}\). Take a maximal disjoint collection of the mass-bearing balls and enlarge them by a factor two.

Thus for a fixed initial pair satisfying (44), the two target tuples are covered by at most \(e^{2\epsilon n}\) pairs of balls of radius \(O(2^{-s})\).

The use of the smaller depth \(s\) is essential. No pointwise doubling or exact-dimensionality hypothesis on \(\nu\) is being made.

### Step 4. The adjoint action

Fix such an initial pair \(m,m'\), and choose a component in which their distance is maximal. Its source factor is some \(b\).

Use determinant-one matrix lifts \(A,A'\) of this component, and write
\[
R=A^{-1}A',\qquad
R_0=R-\tfrac12\operatorname{tr}(R)I,\qquad
U=R_0/\|R_0\|.
\]

On the compact initial set,
\[
\|R_0\|\ge c\,d(m,m')\ge c\,2^{-s}.
\tag{45}
\]
This follows by comparison with the distance of a determinant-one matrix to the two scalar matrices, or by compactness away from the diagonal and the invertible differential near the diagonal.

The deck word gives, by (37), a transformation of both tuples. The relative matrix of the transformed component is
\[
B^{-1}RB,\qquad B=\rho_b(\gamma_W),
\]
with a possible overall sign from choices of lifts.

A pair of target balls as above specifies the traceless part of this relative matrix up to \(O(2^{-s})\). Division by \(\|R_0\|\) therefore specifies
\[
B^{-1}UB
\tag{46}
\]
up to a fixed bounded error, up to a choice of sign.

In particular, for the fixed initial pair there are at most \(O(e^{2\epsilon n})\) possible bounded-radius target balls for (46).

We next bound the probability over words of any one such event.

### Step 5. Uniform anti-concentration for (46)

Write a Cartan decomposition
\[
B=k
\begin{pmatrix}\lambda&0\\0&\lambda^{-1}\end{pmatrix}l,
\qquad k,l\in\mathrm{SO}(2).
\]
The compact frame formula (11) and the positive lower speed give
\[
\lambda^2\ge e^{\kappa n}
\tag{47}
\]
for some uniform \(\kappa>0\), for large \(n\).

Put
\[
k^{-1}Uk=
\begin{pmatrix}a&b\\c&-a\end{pmatrix}.
\]
Then
\[
B^{-1}UB
=l^{-1}
\begin{pmatrix}a&\lambda^{-2}b\\
\lambda^2c&-a
\end{pmatrix}l.
\tag{48}
\]

Suppose it lies within a fixed bounded distance of a prescribed matrix \(Z\).

There are two possibilities.

* If \(\|Z\|\le e^{\kappa n/2}\), equation (48) implies
  \[
  |c|\le C e^{-\kappa n/2}.
  \]
  In terms of the attracting Cartan direction \(x=k[e_1]\) of \(B\), this says
  \[
  |\det(x,Ux)|\le C e^{-\kappa n/2}
  \]
  for a unit representative \(x\).

  The quadratic form \(x\mapsto\det(x,Ux)\) has coefficient norm bounded below uniformly for unit traceless \(U\). Indeed this linear assignment is injective on traceless matrices.

  By the quadratic sublevel estimate of Lemma 9.1, the attracting direction lies in a bounded number of arcs of diameter \(O(e^{-\kappa n/4})\).

* If \(\|Z\|> e^{\kappa n/2}\), the large term in (48) dominates all the others. The image line of the rank-one matrix \(l^{-1}E_{21}l\) is \(l^{-1}[e_2]\), the attracting Cartan direction of \(B^{-1}\).

  Choose a largest column of \(Z\). Its projective direction determines \(l^{-1}[e_2]\) to accuracy \(O(e^{-\kappa n/2})\), since the remaining terms and the permitted error have bounded norm.

Thus the event that (46) lies in the specified bounded-radius ball forces one of the two Cartan directions of the word into a bounded collection of exponentially small arcs.

These directions are exponentially close, uniformly over representatives of a word, to the initial forward and terminal backward endpoints in the source factor, with the roles reversed for a backward word. This follows again from (11) and bounded frames.

Lemma 4.1, applied at the two ends using stationarity, gives a set of words of probability arbitrarily close to one on which the marginal word probability of the event for **any** fixed unit traceless \(U\) and **any** fixed target \(Z\) is at most
\[
C e^{-b_0 n}
\tag{49}
\]
for some \(b_0>0\).

One precise way to choose the word set is to retain words for which the conditional probability that their two true endpoints lie in the good small-ball sets is at least \(1/2\). The loss of probability is arbitrarily small. The geometric approximation common to the word then allows the estimate with a factor two.

This argument is uniform over the finitely many source factors.

### Step 6. Contradiction

Restrict the paired experiment above to the good words. We retain a fixed positive probability of the event in Steps 2–3.

On the likelihood-good event for both copies, its joint law is dominated by
\[
e^{2\eta n}\,\Pr_W\otimes\nu\otimes\nu.
\]

For each fixed initial pair in this product, the preceding target-covering argument and (49) bound the probability over \(W\) by
\[
C e^{2\epsilon n-b_0n}.
\]
The centers of the target balls may depend on the initial pair, which is permitted since the integration over words now uses its marginal law.

After integration, the paired event consequently has probability at most
\[
C\exp((2\eta+2\epsilon-b_0)n).
\]

Choose \(\epsilon>0\) sufficiently small and then \(0<\eta<\epsilon\) so that this exponent is negative.

This contradicts the fixed positive lower bound and excludes non-atomicity.

Ergodicity now gives concentration on a single countable orbit. \(\square\)

This argument is helpful beyond the proposed theorem. It avoids inferring countability just from having a zero-entropy common factor, which would be an invalid inference.

---

# 11. Cancellation of coefficients

We can now prove the crucial class-by-class vanishing.

Let \(C_1,\ldots,C_r\) be the parallel classes obtained in Section 8 and choose one representative \(b_a\) in each.

Put
\[
c_a=\sum_{i\in C_a}h_i.
\]

Because the tuple \(M\) has an atom, restrict to a positive-measure future set on which it is constant.

By Lusin's theorem, further restrict to a compact positive-measure subset \(K\) on which

* the future endpoints are continuous;
* \(F\mapsto\lambda_F\) is weakly continuous;
* the relevant finite coordinate charts can be used uniformly.

We also retain the almost-sure conclusions of the preceding sections. One can make the last restriction first and apply inner regularity and Lusin on the resulting set.

Future endpoints have no atoms, so we can find distinct futures \(F_n,G_n\in K\) with a common limit \(F_*\in K\) and distinct forward endpoints.

Write
\[
f_{a,n}=f_{b_a}(F_n),\qquad
g_{a,n}=f_{b_a}(G_n),\qquad
\delta_{a,n}=g_{a,n}-f_{a,n}.
\]

Suppose some \(c_a\ne0\). Divide by
\[
D_n=\max_{a:c_a\ne0}|\delta_{a,n}|.
\]
This number is nonzero, since the boundary maps are injective.

Pass to a subsequence for which
\[
\delta_{a,n}/D_n\longrightarrow u_a
\quad(c_a\ne0).
\]
At least one \(|u_a|=1\) for an index with \(c_a\ne0\).

Choose arbitrary \(p,q\in\operatorname{supp}\lambda_{F_*}\).

Weak continuity of the conditional measures allows choices
\[
p_n\in\operatorname{supp}\lambda_{F_n},\qquad
q_n\in\operatorname{supp}\lambda_{G_n}
\]
converging to \(p,q\). These endpoint pairs are in the lifted contact support. It suffices here to use the almost-sure conditional support statement, since the contact support is closed.

Apply (15).

Within each class the four projective points are related by exactly the same Möbius transformation, by constancy of \(M\). Cross ratios are consequently identical within the class, with no error.

The inequality reduces to the sum over representatives with weights \(c_a\).

Use (17), divide by \(D_n\), and pass to the limit:
\[
\sum_{a:c_a\ne0}c_a u_a
 \left(\frac1{q_{b_a}-f_{b_a,*}}
       -\frac1{p_{b_a}-f_{b_a,*}}\right)\ge0.
\tag{50}
\]

Interchanging the limiting pasts gives the opposite inequality.

Hence the affine functional
\[
\sum_{a:c_a\ne0}c_a u_a y_{b_a}
\]
is constant on the conditional support.

It is therefore constant on its affine span. But the representative coordinates have independent linear parts on that span. Every \(c_a u_a\) must vanish, a contradiction.

We have proved
\[
\sum_{i\in C_a}h_i=0
\qquad\text{for every }a.
\tag{51}
\]

Notice that the proof has avoided the quantitative close-futures selection from the proposed sketch, because the stronger countability lemma gives a positive-measure set of exact constancy.

For the balance theorem alone, one can dispense with the countability lemma. The zero-information covering estimates and (18) give pairs of close futures whose projective maps are exponentially closer than their forward displacements, as suggested in the question. Equation (50) then follows with a vanishing error. Exact constancy makes that comparison particularly transparent.

Together with (30), this proves (3)–(6).

---

# 12. From an atom to a common subgroup

Choose an atom \(m=(m_i)\) of the tuple and let
\[
G=\{\gamma\in\Gamma:
 \rho_i(\gamma)m_i=m_i\rho_{b(C)}(\gamma)
 \text{ for every }C,\ i\in C\}.
\tag{52}
\]

For almost every trajectory starting at this atom there are returns to the atom in both positive and negative time. The corresponding deck displacements belong to \(G\) by (37).

Those displacements track the lifted geodesic at bounded distance. Thus its forward and backward endpoints belong to \(\Lambda G\).

The subgroup is non-elementary. Otherwise its limit set has at most two points, contradicting the non-atomic endpoint estimates on the positive-measure atom.

The same argument for the other atoms gives the corresponding translates of \(\Lambda G\); the atom set is a single orbit.

Moreover, the returns take place in the compact region of the chosen lifts in the covering surface for \(G\), so the indicated lifted geodesics are recurrent there.

By (52) the restrictions within each block are conjugate. Combining this with (51) gives
\[
H(\gamma)=0\qquad(\gamma\in G).
\tag{53}
\]

This completes Theorem A.

## Proof of Theorem B

Necessity follows from Theorem A and ergodic decomposition. The nonnegativity of \(H\) means that every ergodic component of a contact measure is itself a contact measure. Entropy is affine under ergodic decomposition.

For sufficiency, suppose a non-elementary subgroup satisfies the block conjugacy and balance conditions.

Take two independent hyperbolic elements and sufficiently large powers of them. They generate a convex-cocompact free subgroup of rank two by the elementary ping-pong construction on the boundary circle.

All its closed geodesics have \(H=0\). Its compact nonwandering geodesic set carries a positive-entropy invariant probability, for instance from the reduced-word coding of the free group with its bounded positive roof.

Its projection to \(T^1X\) preserves positive entropy. On the compact nonwandering set the covering projection has bounded finite multiplicity, as follows by covering that compact set by finitely many injectivity neighborhoods.

All invariant measures on the projected set are contact measures. One can see this directly from conjugacy of the restricted representations and the length-cocycle construction, or from density of periodic orbits in the free convex-cocompact geodesic flow and the uniform support bound in Lemma 3.1.

An ergodic positive-entropy component gives the desired measure.

This proves Theorem B. \(\square\)

---

# 13. The sign issue for triples

Before proving the subsurface classification we need to exclude a single positive coefficient when the coefficient sum is zero.

I include an elementary version of the average-stretch argument.

## Lemma 13.1. Average stretch and the full-support case

Let \(X\) be a closed hyperbolic metric, and let \(\mu_X\) be its normalized Liouville probability. Then for every other marked hyperbolic metric \(Y\),
\[
\ell_Y(\mu_X)\ge1.
\tag{54}
\]

If a balanced functional of the form
\[
\ell_X-\sum_j a_j\ell_{Y_j},
\qquad a_j>0,\quad\sum_j a_j=1,
\tag{55}
\]
is nonnegative on all currents, then each \(Y_j=X\) as a marked metric.

### Proof

The first assertion can also be obtained from entropy comparison and the unit topological entropy of the target hyperbolic geodesic flow.

Here is a direct boundary argument for it.

The boundary conjugacy \(\xi:\partial\mathbb H_X^2\to\partial\mathbb H_Y^2\), being monotone in local coordinates, has finite derivative at Lebesgue-almost every point \(f\).

At such an \(f\), small intervals based at \(f\) have image diameter \(O_f\) of their original diameter.

Take deck elements \(\gamma_n\) carrying the reference origin within bounded distance of the point at time \(n\) of a ray to \(f\).

There are two points \(u,v\) in a fixed finite boundary net, uniformly separated from each other and from the repelling Cartan direction, such that
\[
d(\gamma_nu,f)+d(\gamma_nv,f)\le Ce^{-n}.
\]

The target images of these points are within \(O_f(e^{-n})\) of \(\xi(f)\). On the other hand, a Möbius transformation with displacement \(d_Y(o,\rho_Y(\gamma_n)o)\) has minimum angular derivative at least \(e^{-d_Y(o,\rho_Y(\gamma_n)o)}\). The finitely many possible original target pairs have a positive separation bound. Hence
\[
d_Y(o,\rho_Y(\gamma_n)o)\ge n-O_f(1).
\]

Tracking of the marked quasi-geodesic gives the same lower bound, up to a bounded error, for its forward Busemann displacement.

The forward endpoint of Liouville-almost every lifted vector is a Lebesgue-typical point in this argument. The ergodic theorem, or integration and Fatou's lemma with (9), proves (54).

Now evaluate (55) on \(\mu_X\). Nonnegativity and (54) force equality.

The Liouville probability has full support. Lemma 3.1 therefore implies that all closed geodesics have cost zero.

Thus both the functional in (55) and its negative vanish on all currents. Apply (15) in both signs. For crossing pairs, the complementary cross-ratio argument in the next section forces identical cross ratios in all the active metrics.

In particular the boundary conjugacies preserve cross ratios of all cyclically ordered quadruples. A homeomorphism of the projective line with this property is Möbius, as follows by fixing three points and using the fourth cross-ratio coordinate.

Equivariance gives conjugacy of the holonomies and hence equality of the marked metrics. \(\square\)

For two distinct active metrics this already excludes a balanced nonnegative functional.

For three distinct metrics with a positive-entropy ergodic contact, balance requires a single block of size three. There cannot be just two active indices. The sign arrangement with a single positive coefficient is excluded by Lemma 13.1.

The only remaining possibility is (8).

---

# 14. Crossing geometry for a single negative coefficient

Assume (7).

Consider the lifted contact support in the space of geodesics without orientation. It is closed and \(\Gamma\)-invariant.

## 14.1. All crossing angles are preserved

Let two lifted contact lines cross transversely. For appropriate labeling of their endpoints, the absolute cross ratio in (15) is a number \(A_i\in(0,1)\).

Reversing one of the lines replaces it by \(1-A_i\). This is the elementary determinant or Plücker identity for four alternating points on the projective circle.

The two inequalities (15) give
\[
A_0\le\prod_{i=1}^m A_i^{a_i},
\qquad
1-A_0\le\prod_{i=1}^m(1-A_i)^{a_i}.
\]
Weighted arithmetic–geometric mean yields
\[
\begin{split}
1
&\le\prod_i A_i^{a_i}+\prod_i(1-A_i)^{a_i}\\
&\le\sum_i a_i A_i+\sum_i a_i(1-A_i)=1.
\end{split}
\]
Equality in the weighted arithmetic–geometric mean forces
\[
A_i=A_0\qquad\text{for every }i.
\tag{56}
\]

The quantities \(A_i\) are the squared half-angle functions of the crossing angles. Hence all corresponding crossing angles agree, with the order of endpoints specifying the oriented-angle convention.

This applies to arbitrary contact lines, including lines drawn from different contact supports.

## 14.2. Distances between successive crossings

Fix an oriented contact line \(l\) and two transverse contact lines \(k,k'\) meeting it.

First suppose that \(k,k'\) are ultraparallel, with \(k'\) crossing \(l\) later than \(k\).

Normalize in the upper half-plane so that \(l\) runs from \(0\) to \(\infty\) and the intersection with \(k\) is at height \(1\).

By (56), in every active metric the endpoints of \(k\) are
\[
-a,\ b,\qquad a,b>0,\quad ab=1,
\]
with the same \(a,b\).

The endpoints of \(k'\) are
\[
-ce^{t_i},\ de^{t_i},
\qquad c,d>0,\quad cd=1,
\]
where \(c,d\) are likewise fixed by its angle with \(l\), and \(t_i\) is the signed hyperbolic distance between the crossings along \(l\) in the \(i\)-th metric.

Ultraparallelism and the nesting order imply \(ce^{t_i}>a\), \(de^{t_i}>b\).

Choose opposite orientations of the transversals in (15). The relevant logarithmic cross ratio is
\[
\Phi(t_i)=
\log\frac{(ce^{t_i}-a)(de^{t_i}-b)}
{(a+b)(c+d)e^{t_i}}.
\tag{57}
\]

On its domain,
\[
\Phi'(t)=
\frac{ce^t}{ce^t-a}+
\frac{de^t}{de^t-b}-1>0,
\]
and
\[
\Phi''(t)=
-\frac{ace^t}{(ce^t-a)^2}
-\frac{bde^t}{(de^t-b)^2}<0.
\]

Thus (15) and strict concavity give
\[
\Phi(t_0)\le\sum_i a_i\Phi(t_i)
\le\Phi\left(\sum_i a_i t_i\right).
\]
Since \(\Phi\) is increasing,
\[
\sum_i a_i t_i-t_0\ge0.
\tag{58}
\]
Equality in (58) forces \(t_i=t_0\) for all \(i\).

## 14.3. Recurrence forces equality

We now show that equality holds for all the relevant crossing distances. This step is necessary because equality of crossing angles alone is insufficient to justify the desired global gluing.

First let \(l\) be a typical recurrent line from Lemma 3.2. Fix one transversal \(k\) in the contact support.

Choose both positive and negative return sequences \(\gamma_n^\pm\) for \(l\) with signed cocycle tending to zero. The lines \(\gamma_n^\pm k\) cross \(l\) at positions tending to the two ends of \(l\).

More precisely, let \(z_i=l_i\cap k_i\). Then
\[
(\rho_i(\gamma_n^\pm)^{-1}l_i)\cap k_i\longrightarrow z_i
\]
by convergence of the returning frames and transversality. Applying the Busemann cocycle shows that the signed position of \(l_i\cap \rho_i(\gamma_n^\pm)k_i\) relative to \(z_i\) is
\[
s_i(v,t_n^\pm)+o(1).
\tag{59}
\]
Here the difference between the averaged position and the position of the intersection cancels at the two ends, by convergence of the return data.

Consequently the weighted signed displacement difference between the two distant transversals tends to zero.

Take any fixed two ultraparallel transversals in their order along \(l\).

For sufficiently large positive and negative returns, the two distant transversals are each ultraparallel to both fixed transversals. Their endpoints tend to the corresponding ideal endpoints of \(l\), whereas those of the fixed transversals avoid them. They also have the required nesting order.

Split the interval between the distant transverse intersections into three successive intervals, with the two fixed transverse intersections in the middle.

Each interval has a nonnegative weighted displacement difference by (58). The sum tends to zero by (59). The middle difference, which is fixed, must be zero.

Strictness in (57) proves that the fixed crossing distances agree in every metric.

For any two transversals, without a disjointness assumption, choose a third, sufficiently distant return transversal which is ultraparallel to both. The distances to this third transversal agree by the just established result. Subtract their signed distances.

Thus along \(l\), **every pair of contact crossings has the same signed separation in all the metrics**.

Finally, approximate an arbitrary contact line \(l\) by such recurrent contact lines, keeping the two fixed transversals. Transverse intersections are stable and their positions depend continuously on the endpoint data. The equality extends to \(l\).

This proves the assertion for the entire lifted contact support.

---

# 15. The common subsurfaces

Make a graph whose vertices are the lifted unoriented contact geodesics, joining two vertices when their lines cross transversely.

Call a component nontrivial if it contains a crossing pair.

## 15.1. A component determines an isometry

For a crossing pair, equality of the oriented crossing angles gives a unique orientation-preserving isometry of the reference hyperbolic plane to the \(i\)-th plane taking both lines and their four correspondingly labeled endpoints to their partners.

If two crossing pairs share a line, equality of signed crossing separations from Section 14.3 shows that the isometries agree on this line with its parametrization. They are therefore identical.

Propagate along graph paths.

Every nontrivial component \(C\) possesses a single isometry \(M_{C,i}\) which takes all of its lines, with the prescribed endpoint identification, to the corresponding lines of the \(i\)-th metric.

If \(G_C\) is its stabilizer in \(\Gamma\), uniqueness gives
\[
M_{C,i}\rho_0(\gamma)=\rho_i(\gamma)M_{C,i}
\qquad(\gamma\in G_C).
\tag{60}
\]

## 15.2. Convex hulls of components

Let \(K_C\) be the closed convex hull of all the ideal endpoints of lines of \(C\).

The union \(U_C\) of the lines of \(C\) is path connected.

If \(d\) is a line in a distinct component, none of the lines of \(C\) crosses it. Therefore the connected set \(U_C\) lies on one side of \(d\). Convexity gives
\[
d\cap\operatorname{int}K_C=\varnothing.
\]

For another nontrivial component \(D\), its connected line union lies in one of the closed complementary half-planes of \(\operatorname{int}K_C\). Indeed these half-planes are separated from one another in the hyperbolic plane by that convex interior. Its convex hull also lies in that half-plane.

It follows that
\[
\operatorname{int}K_C\cap\operatorname{int}K_D=\varnothing
\qquad(C\ne D).
\tag{61}
\]

In particular \(\operatorname{int}K_C/G_C\) embeds in the original surface.

## 15.3. Identification with a convex core

We claim
\[
K_C=\operatorname{Hull}(\Lambda G_C).
\tag{62}
\]

For a typical recurrent line \(l\in C\), choose a crossing line \(k\in C\). Along its returning sequence the translates \(\gamma_n k\) cross \(l\). Thus those translates are in \(C\), and \(\gamma_n C=C\).

Returns in both directions show that both endpoints of \(l\) belong to \(\Lambda G_C\).

Every crossed line of \(C\) is a limit of such recurrent lines which still cross a fixed transversal in \(C\), by the density of recurrent lines of the contact measures. Consequently all its endpoints belong to \(\Lambda G_C\).

A crossing pair supplies at least four distinct points, so \(G_C\) is non-elementary.

Conversely \(K_C\) is nonempty, closed, convex and \(G_C\)-invariant. The orbit of an interior point accumulates on \(\Lambda G_C\), so its closed convex hull contains \(\operatorname{Hull}(\Lambda G_C)\).

This proves (62).

## 15.4. Compactness of the core

The interior quotient in (61) has finite area because it embeds in a compact hyperbolic surface. The subgroup has no parabolics.

Here are details of the standard finite-area convex-core argument in this setting.

In the covering surface \(Y=\mathbb H^2/G_C\), exhaust by connected compact subsurfaces containing fixed noncommuting loops, filling in compact complementary components. The remaining boundaries are essential and can be taken pairwise nonparallel.

Straightening the boundaries to geodesics gives compact hyperbolic subsurfaces in the convex core. Their negative Euler characteristics are bounded by the core area divided by \(2\pi\), by Gauss–Bonnet.

They therefore stabilize. Equivalently, the ranks of the fundamental groups of such an exhaustion are bounded. After stabilization the enlargements only add annular collars, since all compact complementary components have been filled and any other addition would increase the negative Euler characteristic.

The surface group of the cover is thus finitely generated. Its compact geodesic-boundary core is the convex core, because the convex lift of a compact carrying subsurface with geodesic boundary contains the hull of the limit set, and the tightened boundary lies in that hull.

There are no cusps, so this core is compact.

Each nontrivial core has area at least \(2\pi\). The embedded interiors are disjoint by (61). There are consequently only finitely many component orbits.

By (60) all these cores are marked-isometric in all the active metrics. The interior embeddings and their geodesic boundary curves give precisely subsurfaces of the surface cut along a multicurve. A pair of boundary curves in the cut surface may project to the same cutting curve.

## 15.5. The remaining contact lines

Every line which has a contact crossing belongs to one of the preceding hulls.

A contact line with no crossing cannot meet the interior of any such hull, by the connectedness and half-plane argument used in (61).

The remaining lines have no transverse intersections with each other. They form, including any limiting boundary lines, a geodesic lamination in the complement of the core interiors.

Conversely, any line whose two endpoints lie in a common \(\Lambda G_C\) is in the contact support. Indeed, closed axes of \(G_C\) have zero cost by (60) and (7), and their endpoint pairs are dense in the ordered-pair space of \(\Lambda G_C\). The latter density follows, for example, by taking large powers of two hyperbolic elements with prescribed attracting and repelling neighborhoods.

The contact support is closed.

Lemma 3.1 also implies that any invariant measure on the remaining lamination is a contact measure.

This proves the asserted support description.

Finally, an invariant probability carried by a geodesic lamination cannot have positive entropy. In the present argument this can be seen without a separate lamination entropy theorem. In any lift rectangle with separated forward and backward arcs, a noncrossing family is an ordered correspondence. The intervals between two distinct pasts over the same future have pairwise disjoint interiors as the future varies. Hence at most countably many futures have multiple pasts.

The future marginal of a positive-entropy measure is non-atomic, and its conditional past law is non-atomic by Lemma 4.1. These facts contradict the ordered-correspondence property.

An ergodic positive-entropy measure must therefore be carried by a single common subsurface.

This completes Theorem C and Corollary D. \(\square\)

---

# 16. A further lamination statement

The preceding elementary arithmetic–geometric mean argument also handles the strict one-negative case
\[
H=\sum_{i=1}^m a_i\ell_i-\ell_0,\qquad
a_i>0,\qquad A=\sum_i a_i>1.
\tag{63}
\]

Indeed a crossing would give
\[
A_0\le x^A,\qquad
1-A_0\le(1-x)^A,
\]
where
\[
x=\sum_i(a_i/A)A_i\in(0,1).
\]
But
\[
x^A+(1-x)^A<1.
\]

Thus there are no crossings in the entire contact support.

**Every contact current in (63) is a measured lamination, and all of them are carried by a common geodesic lamination.**

This includes the familiar maximal-stretch configuration for two metrics. It also explains the exceptional behavior of the balanced case \(A=1\), where crossing components can survive but must be isometrically preserved.

For arbitrary mixed signs the no-crossing conclusion does not follow from Theorem A, and I do not claim it.

---

# 17. Counting and growth-indicator consequences

The balance obstruction has a direct counting consequence of the type studied by Canary and Kim.

Let
\[
\ell(\gamma)=(\ell_1(\gamma),\ldots,\ell_d(\gamma))
\]
and let \(\kappa(\gamma)\) denote the vector of displacements of chosen origins in the target planes.

Use \(X_1\) as reference and write
\[
\mathcal E(H)=
\sup\{h_\mu(g^1):\mu\text{ invariant},\ H(\mu)=0\}.
\tag{64}
\]
For an empty supremum in the counting statements below take zero.

One has the following useful stronger consequence:
\[
\begin{split}
\mathcal E(H)
&=\lim_{\epsilon\downarrow0}
\limsup_{T\to\infty}
\frac1T\log\!\left(
1+\#\{[\gamma]:
\ell_1(\gamma)\le T,\,
H(\gamma)\le\epsilon\ell_1(\gamma)\}\right)\\
&=\limsup_{T\to\infty}
\frac1T\log\!\left(
1+\#\{[\gamma]:
\ell_1(\gamma)\le T,\ H(\gamma)=0\}\right).
\tag{65}
\end{split}
\]
Either orientation convention gives the same rates.

In particular the exponent at a supporting face is already detected by exactly contacting closed geodesics.

There is also a Cartan version:
\[
\mathcal E(H)=
\lim_{\epsilon\downarrow0}\limsup_{T\to\infty}\frac1T
\log\!\left(
1+\#\{\gamma:\kappa_1(\gamma)\le T,\
|h\cdot\kappa(\gamma)|\le\epsilon\kappa_1(\gamma)\}\right).
\tag{66}
\]

I give the argument, since the passage from invariant measures to boundary counting is a genuine extra step.

## 17.1. Upper bound

The usual separated-set entropy argument gives the required upper bound, as follows.

For a family of distinct closed geodesics of reference lengths in a bounded-width time interval near \(T\), choose one initial vector on each.

After subdividing this interval into finitely many sufficiently small intervals, these vectors are uniformly separated for the orbit metric of duration \(T-O(1)\). If two of the orbits stayed closer than a sufficiently small fixed constant throughout, lift them close at the initial time and use uniqueness of the close lift throughout the segment. Their almost equal periods and injectivity radius imply the same deck transformation up to conjugacy.

For Cartan displacements choose the initial vectors of the segments from a fixed origin to \(\gamma o\). The same lifting argument gives uniform separation after subdivision of the time interval. Distinct deck elements have uniformly separated endpoint images of the origin.

Let a set of \(N_T\) such separated vectors have empirical-measure constraints approaching contact. Put the uniform distribution on the selected vectors and average its time translates over the duration of the segment.

Any weak limit is invariant. For closed orbits its length means are given by integration of \(r_i\). For displacement segments the same equality holds with a uniformly bounded error in each time integral, by quasi-geodesic tracking and the bounded transfer between \(s_i\) and \(b_i\).

Hence, for constraints tending to contact, every such weak limit is a contact measure.

For clarity, the entropy estimate used here follows by choosing a finite partition of diameter smaller than the separation constant and boundary null for the limiting average measure. Its long-name entropy on the initial uniform measure is at least \(\log N_T\).

Splitting names into blocks of length \(k\), averaging over the \(k\) possible offsets, and using concavity gives
\[
\frac1T\log N_T
\le\frac1k H_{\overline\mu_T}
\left(\bigvee_{j=0}^{k-1}g^{-j}\mathcal P\right)+o(1),
\]
where \(\overline\mu_T\) is the discrete time average and \(k\) is fixed. Weak convergence, then \(k\to\infty\), bounds the rate by the entropy of the limiting time-one invariant measure.

If necessary average that measure over times in \([0,1]\). Its time-one entropy is unchanged by invariance of entropy under the commuting flow maps and affinity of entropy, and it becomes flow-invariant.

Subdividing lengths into bounded-width intervals has only polynomial cost. A positive exponential rate in the cumulative count is realized by a sequence of intervals with times tending to infinity.

This proves the upper bounds in (65)–(66).

## 17.2. Lower bound using returns to the projective atom

Take any ergodic positive-entropy contact \(\mu\), and its atom and subgroup \(G\) from Section 12.

Choose a positive-measure subset of the atom on which the lifted frames in all factors belong to sufficiently small fixed neighborhoods. Intersect with a high-measure entropy-typical set.

For every \(\zeta>0\), one may choose the latter set so that the number of distinct possible deck displacements of return segments of duration \(t\) is at least
\[
\exp((h_\mu(g^1)-\zeta)t)
\tag{67}
\]
along a sequence of times with return intersection of measure bounded below.

Here are the details of this familiar estimate.

Choose a finite partition for an ergodic time map with partition entropy per unit time within \(\zeta/4\) of the full entropy. The typical-name and small-boundary argument of Lemma 4.1, using the full duration apart from \(o(t)\) terminal time, bounds the measure of typical initial vectors with a specified deck displacement by
\[
e^{-(h_\mu(g^1)-\zeta/2)t}.
\]
For fixed displacement the possible forward endpoints are in an arc of diameter \(Ce^{-t}\), and the initial lift region is compact. This is exactly the geometric estimate used in that lemma, now with the name length chosen to occupy a proportion arbitrarily close to one of the entire time.

The ergodic theorem applied to the positive-measure return subset supplies a sequence of times for which its intersection with its inverse image has measure bounded below. Dividing this mass by the last bound gives (67).

Every such deck displacement belongs to \(G\). By (53) its translation-length cost is exactly zero.

The small return-frame neighborhoods ensure
\[
\ell_1(\gamma)=t+O(1)
\]
and that the reference axis meets a fixed compact region. This follows either from (11) and its rank-one limits, or from the uniform separation of the attracting and repelling directions for a near-return.

At most \(O(t+1)\) representatives of a given conjugacy class of this length have axes meeting that region. To see this, take a fundamental segment of the axis of primitive length at most \(t+O(1)\), cover it by \(O(t+1)\) unit balls, and use proper discontinuity to bound uniformly the possible translates of each ball which meet the given compact region.

Thus (67) gives the lower bound for the **exact** closed-geodesic count in (65).

The same elements have \(\kappa_i(\gamma)=\ell_i(\gamma)+O(1)\) in every factor, from the return neighborhoods. They give the lower bound of (66).

Finally take the supremum over ergodic contact measures. Affinity of entropy under decomposition shows that this is (64).

This proves the counting assertions.

## Consequences for the growth indicator

Let \(v\ne0\) be a boundary vector of the multi-Fuchsian limit cone. If it has a supporting functional \(H\) with
\[
H(\mathbf1)\ne0,
\]
then
\[
\boxed{\psi_\rho(v)=0.}
\tag{68}
\]
Indeed every sufficiently narrow cone about the direction of \(v\) imposes an arbitrarily small contact error. All norms are comparable on the length cone, and (66), together with Theorem A, gives zero upper exponential growth.

The same holds if no simultaneous non-elementary subgroup and balanced partition as in Theorem B exist for that supporting functional.

In particular, a tuple satisfying
\[
\ell_i(\gamma)\ne\ell_j(\gamma)
\qquad(\gamma\ne1,\ i\ne j)
\tag{69}
\]
has zero growth indicator on its entire boundary.

Condition (69) holds for a residual full-measure set of tuples of marked hyperbolic metrics. For a fixed nontrivial curve, its length is a nonconstant real-analytic function on Teichmüller space. Thus each pairwise equality for that curve defines a proper real-analytic zero set. There are countably many such conditions.

One obtains an even stronger genericity statement. If the active set has \(k\) elements, an exceptional tuple admits for some fixed nontrivial group element a partition into \(r\le\lfloor k/2\rfloor\) blocks on which the \(k\) lengths are constant within each block. This imposes at least \(k-r\) independent scalar equalities on the regular parts of those length functions. The singular parts of a nonconstant analytic length function have codimension at least one in each singular factor, giving the same upper dimension bound by stratification.

Thus in the full product of Teichmüller spaces the positive-entropy exceptions are contained in a countable union of sets of codimension at least \(k-r\) for each prescribed active set and partition. With distinct metrics the two-active case is impossible, so the union of all such exceptions has codimension at least two.

---

# 18. Why ergodicity is essential

The distinction between an ergodic contact and a general contact measure should be retained in the final theorem.

Here is a construction of a positive-entropy **nonergodic** contact with a nondiagonal length vector for a triple.

Use the convex length coordinates of Bestvina, Bromberg, Fujiwara and Souto, *Shearing coordinates and convexity of length functions on Teichmüller space*, [arXiv:0902.0829](https://arxiv.org/abs/0902.0829), Theorems 1.1 and 1.3.

Their finite-leaved shearing coordinates, or the associated choice of Fenchel–Nielsen coordinates, make the length of every essential closed curve convex. The cuff lengths are linear coordinates.

Choose a pants decomposition and a cuff \(\alpha\), with a pair of pants \(P\) whose boundary cuffs do not include \(\alpha\). For example, one can arrange this on a closed surface of genus at least three.

Vary the length coordinate of \(\alpha\) linearly, keeping the other coordinates fixed, along a sufficiently small nonconstant segment in these convex coordinates. Let its endpoint metrics be \(X_1,X_2\), with midpoint \(X_3\).

The length convexity theorem gives
\[
\frac12\ell_1+\frac12\ell_2-\ell_3\ge0
\tag{70}
\]
on every closed curve, hence on every current.

The three metrics induce the same marked hyperbolic metric on \(P\), since the three boundary lengths of \(P\) are unchanged.

The nonwandering geodesic flow of that pair of pants has a positive-entropy ergodic measure. As a measure on the closed surface it is a diagonal contact of (70).

On the other hand,
\[
\ell_3(\alpha)
=\tfrac12\ell_1(\alpha)+\tfrac12\ell_2(\alpha),
\qquad
\ell_1(\alpha)\ne\ell_2(\alpha).
\]
Thus the periodic measure of \(\alpha\) is a nondiagonal contact.

Take a nontrivial convex combination of the two normalized invariant probabilities in the reference flow. It has positive entropy by affinity, remains in contact by linearity, and is nondiagonal.

This also illustrates why a boundary face can contain positive-entropy components even when a particular nonergodic vector in that face has unequal coordinates.

There is a corresponding caution for directional growth. The vanishing theorem (68) applies to support planes missing the diagonal. The assertion that every individual nondiagonal boundary direction of every triple has zero growth does not follow from an ergodic balance theorem by itself.

---

# 19. Relation to prior work

I independently checked the supplied papers and related references.

### Danciger–Guéritaud–Kassel

Jeffrey Danciger, François Guéritaud and Fanny Kassel, [*Limit cones of multi-Fuchsian representations*](https://arxiv.org/abs/2512.04684), arXiv:2512.04684, version 2.

Their definition of an azimuthal supporting half-space has one exceptional negative coordinate and contains the diagonal ray in its interior. Their Theorem 1.8 identifies the supporting-plane condition for the limit cone with that for the simple hull in this regime.

The strict case in Section 16 gives a related direct contact-support assertion using the two complementary crossing inequalities. The balanced case \(H(\mathbf1)=0\), and arbitrary mixed signs, require additional arguments.

### Canary–Kim

Richard Canary and Dongryul Kim, [*Extremal entropy for products of Fuchsian representations*](https://arxiv.org/abs/2609.10325), arXiv:2609.10325.

Their Theorem 1.1 proves subexponential growth of almost extremally stretched closed geodesics for distinct closed-surface Fuchsian representations. Their Corollary 1.2 gives vanishing of the growth indicator on the two-dimensional limit-cone boundary.

They also distinguish the convex-cocompact free-group case, where a boundary of slope \(1\) may carry positive entropy. In particular their Proposition 1.4 uses common isometric subsurface geometry to obtain positive extremal entropies.

The distinction there is consistent with the balanced subgroup and subsurface conclusions proved above.

### Convexity and related background

* M. Bestvina, K. Bromberg, K. Fujiwara and J. Souto, [*Shearing coordinates and convexity of length functions on Teichmüller space*](https://arxiv.org/abs/0902.0829). In particular, the convexity statement for arbitrary essential curves is the ingredient used in Section 18.
* Matthieu Gendulphe, [*Derivatives of length functions and shearing coordinates on Teichmüller spaces*](https://arxiv.org/abs/1506.06576). This gives derivative formulas for arbitrary closed geodesics in Bonahon shear coordinates.
* Guillaume Théret, [*Convexity of length functions and Thurston's shear coordinates*](https://arxiv.org/abs/1408.5771), for related convexity results.
* F. Bonahon, *The geometry of Teichmüller space via geodesic currents*, Inventiones Mathematicae **92** (1988), 139–162, for the current formalism.
* W. Thurston, [*Minimal stretch maps between hyperbolic surfaces*](https://arxiv.org/abs/math/9801039), for the classical two-metric rigidity and maximal-stretch setting.
* F. Guéritaud and F. Kassel, *Maximally stretched laminations on geometrically finite hyperbolic manifolds*, Geometry & Topology **21** (2017), 693–840, for the associated maximal-stretch lamination theory.

I did not locate an existing proof of the arbitrary-sign balance or the two-sided projective-family countability argument in the relevant papers and public arXiv searches. This is not a claim of exhaustive bibliographical priority.

---

# 20. Final audit of the proposed proof

The following are the points I would insist on retaining in any manuscript.

| Step | Assessment and necessary justification |
|---|---|
| Coding | A finite small-partition coding at an ergodic time step suffices. It must determine the deck transitions. |
| Identification of exponents | Use averaged Busemann positions to get positive speeds, the correct current normalization, and exact diagonal frame identities. |
| Calibration | A bounded closing connector supplies a uniform lower bound and hence a bounded measurable subaction. |
| Cross-ratio inequality | Use recurrent returns with asymptotically zero cost, and take the trace of the product of two normalized rank-one limits. |
| Stationary Segre dimensions | Conditional supports give an inclusion. Stationarity of bounded integer dimensions turns it into equality of spans. |
| Plücker coordinates | Ratios of nonzero coordinates are stationary finite random variables. Integrability of their logarithms is unnecessary. |
| Constancy of charts | Work in moving frames first. For a fixed future the different past-centered charts differ affinely. |
| Affine span | Compose centered dilations, pass to translations, and use polynomiality to obtain real translations. |
| Information | Sample a fixed finite number of conditionally independent pasts, control a Gram determinant, then send the exceptional probability to zero. |
| Reconstruction | Equations (33)–(34) have full future-variable Jacobian rank on every minimal circuit of size at least three. |
| Past measurability of the maps | Different projective maps agreeing at the same past give a quadratic root; simultaneous zero-information covering contradicts the small-ball estimate. |
| Countability | The local mass-depth pairing argument and adjoint expansion give actual atoms without any arithmetic or smooth disintegration assumption. |
| Cancellation | On a positive-measure atom the projective transformations are exactly constant. The cross-ratio variation then forces each block sum to vanish. |
| Triple classification | Complementary crossing inequalities give angle equality. Strict concavity for disjoint transversals and two-sided returns give equality of crossing distances. |
| General measures | The ergodicity restriction on the diagonal conclusion is necessary, as the convexity construction demonstrates. |

The main result can be summarized particularly compactly as
\[
\boxed{
\begin{gathered}
H\ge0,\quad H(\mu)=0,\quad
\mu\ \text{ergodic},\quad h_\mu>0\\[2mm]
\Longrightarrow\
\text{there is a non-elementary }G\le\Gamma
\text{ and a balanced partition of the active indices}\\
\text{such that the representations agree up to conjugacy on }G
\text{ within each block.}
\end{gathered}}
\]

It implies the proposed equal-average balance law. In the one-negative balanced case, the subgroup geometry upgrades to common marked subsurfaces.

For arbitrary mixed signs with several positive and several negative coefficients, the common-subgroup conclusion is the strongest classification established here. I have not established a general upgrade to embedded common subsurfaces in that regime.