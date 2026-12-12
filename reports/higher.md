I get an affirmative result for **arbitrary finite tuples of Hitchin representations, with arbitrary linear combinations of their simple-root lengths**. The obstruction is the one proposed in the question, with a stronger algebraic conclusion about the classes in the partition.

There is also a fairly strong answer to the subsurface question. For three distinct marked hyperbolic surfaces, a positive-entropy ergodic contact is carried by a common isometric subsurface. There is a higher-rank version of this assertion for a particular natural length functional. In \(\mathrm{SL}_3\) it is the normalized Hilbert length.

I give the arguments below. These are proposed research results, with proofs, rather than assertions that these theorems already appear in the literature. I used independent subagent work and adversarial review to check the main steps. The most useful improvement over the sketch in the question is an entropy lemma which eliminates the need for approximate recovery of poles, Möbius maps, or conditional algebraic varieties.

## 1. Main results

Let \(S\) be a closed oriented surface of genus at least two, and put \(\Gamma=\pi_1(S)\).

Consider a finite collection of Hitchin representations
\[
 \rho_i:\Gamma\longrightarrow G_i,
\]
where the \(G_i\) are split real simple groups. One can take all the \(G_i=\mathrm{PSL}_{d_i}(\mathbb R)\) throughout if preferred.

Write \(\Pi_i\) for their simple roots, and let
\[
 \mathcal I=\coprod_i\Pi_i.
\]
For \(a=(i,\alpha)\in\mathcal I\), set
\[
 \ell_a(\gamma)=\alpha(\lambda(\rho_i(\gamma))),
\]
where \(\lambda\) is the Jordan projection. In type \(A\), these are
\[
 \ell_{i,k}(\gamma)=
 \log\frac{|\lambda_k(\rho_i(\gamma))|}
 {|\lambda_{k+1}(\rho_i(\gamma))|}.
\]

Use the geodesic flow of any auxiliary hyperbolic metric. The lengths extend to integrals of Hölder observables on this flow. Write \(L_a(\mu)\) for the integral against an invariant probability measure \(\mu\).

For nonsymmetric root lengths we use **oriented** periodic orbits and invariant measures. All the statements concerning symmetric lengths descend to ordinary geodesic currents.

### Theorem A — Entropy obstruction for Hitchin representations

Suppose
\[
 H=\sum_{a\in\mathcal I}h_a\ell_a
\]
is nonnegative on every nontrivial element of \(\Gamma\).

Suppose that \(\mu\) is an ergodic invariant probability measure with
\[
 h_\mu>0,\qquad H(\mu)=0.
\]

Then, for every \(r>0\),
\[
 \boxed{\displaystyle
 \sum_{\{a:L_a(\mu)=r\}}h_a=0.}
 \tag{1}
\]

In fact there is a refinement of the partition by equal average lengths into classes \(C\) for which
\[
 L_a(\mu)=L_b(\mu)\quad(a,b\in C),
 \qquad
 \sum_{a\in C}h_a=0.
 \tag{2}
\]

These refined classes are the fibers of a restriction map from ambient simple roots to the simple roots of a semisimple Lie algebra obtained from the conditional past of the measure.

In particular,
\[
 \boxed{\sum_a h_a=0.}
 \tag{3}
\]

No genericity, Zariski density of the original tuple, or distinctness of the representations is required.

For \(\mathrm{PSL}_2\), this proves the proposed theorem in the question independently of its recovery-of-poles argument.

### Consequences

1. **Off-diagonal supporting planes.** If a supporting functional does not vanish on the vector \(\mathbf 1\) in simple-root coordinates, all its contact measures have zero entropy.

2. **Single Hitchin \(\mathrm{SL}_3\).** Every proper relative boundary face of the Jordan limit cone has zero entropy. In particular, for non-Fuchsian Hitchin \(\mathrm{SL}_3\), both extremal rays have zero extremal entropy.

3. **Two simple-root lengths.** If two Hitchin simple-root length functions are distinct as marked length functions, their extremal ratios have zero entropy. This applies across different representations and different dimensions.

4. **Three distinct hyperbolic metrics.** Every positive-entropy ergodic boundary contact is diagonal.

The following strengthens the fourth conclusion.

### Theorem B — Common subsurface rigidity

Let \(X_1,X_2,X_3\) be distinct marked hyperbolic metrics. Suppose a nonzero supporting functional of their length cone has a positive-entropy ergodic contact measure.

There is a compact hyperbolic surface \(Y\) with geodesic boundary, obtained from an essential subsurface of \(S\) by geodesic straightening, such that

* the three induced marked hyperbolic structures on \(Y\) are isometric;
* the measure is carried by the geodesics of \(Y\);
* the entire cone of currents carried by \(Y\) is in the supporting face.

The subsurface has non-elementary fundamental group. Its interior embeds, with the usual allowance for two boundary copies of a curve along which the surface was cut.

Conversely, for a supporting functional vanishing on the diagonal, such a common subsurface provides positive-entropy contact measures.

This is also true for any number of hyperbolic metrics when precisely one active coefficient is negative.

### Theorem C — A higher-rank common subsurface theorem

For a Hitchin \(\mathrm{PSL}_d\) representation define
\[
 W_d(\rho,\gamma)=
 \frac{2}{\binom{d+1}{3}}
 \sum_{k=1}^{d-1}\omega_k(\lambda(\rho(\gamma))),
 \tag{4}
\]
where \(\omega_k\) are the fundamental weights.

This normalization gives hyperbolic length on the principal Fuchsian locus. In particular,
\[
 W_2=\ell_X,\qquad
 W_3=\frac12\log\frac{\lambda_1}{\lambda_3}.
\]

Suppose
\[
 H=\sum_{i=1}^m b_i W_{d_i}(\rho_i)-\ell_X\geq0,
 \qquad b_i>0.
 \tag{5}
\]

If there is a positive-entropy ergodic contact, then
\[
 \sum_i b_i=1,
\]
and there is a subsurface \(Y\) as in Theorem B on which every \(\rho_i\) is conjugate to the principal Fuchsian representation of \(X|_Y\).

The proof uses a sharp Ptolemy inequality for positive flag quadruples. The choice of length in (4) is important.

I will also give a limitation of Theorem A for general Borel-Anosov representations, and an explicit nontrivial Hitchin \(\mathrm{SL}_3\) example with positive-entropy contact.

---

## 2. Literature and the relation to the question

The following are the principal references I used.

* Danciger–Guéritaud–Kassel, [*Limit cones of multi-Fuchsian representations*](https://arxiv.org/abs/2512.04684), especially Theorem 1.8 and §2–3. Their asymptotic slack at a crossing is the negative logarithm of a squared half-angle cosine. Their azimuthal supporting functionals have one negative coefficient and strictly positive value on the diagonal.

* Canary–Kim, [*Extremal entropy for products of Fuchsian representations*](https://arxiv.org/abs/2609.10325), Theorems 1.1 and 1.3, Corollary 1.2, Propositions 1.4 and 1.7. They establish zero extremal entropy for two distinct closed Fuchsian structures and exhibit positive boundary entropy in other settings.

* Labourie, [*Anosov flows, surface groups and curves in projective space*](https://arxiv.org/abs/math/0401230). This supplies the Frenet and hyperconvex boundary theory in type \(A\).

* Fock–Goncharov, [*Moduli spaces of local systems and higher Teichmüller theory*](https://arxiv.org/abs/math/0311149), particularly the positive configuration theory and Theorems 1.14–1.15.

* Guichard–Labourie–Wienhard, [*Positivity and representations of surface groups*](https://arxiv.org/abs/2106.14584), Theorem A, for the general Anosov property of positive representations.

* Bridgeman–Canary–Labourie–Sambarino, [*The pressure metric for Anosov representations*](https://arxiv.org/abs/1301.7459), for Hölder reparametrizations and thermodynamic formalism.

* Potrie–Sambarino, [*Eigenvalues and entropy of a Hitchin representation*](https://arxiv.org/abs/1411.5405), and Bridgeman–Canary–Labourie–Sambarino, [*Simple root flows for Hitchin representations*](https://arxiv.org/abs/1708.01675), particularly Theorem 1.1 of the latter, for simple-root entropy.

* Carvajales–Dai–Pozzetti–Wienhard, [*Thurston's asymmetric metrics for Anosov representations*](https://arxiv.org/abs/2210.05292), for the relationship between spectral domination, entropy, and rigidity.

* Bucher–Burger–Iozzi, [*The bounded Borel class and complex representations of 3-manifold groups*](https://arxiv.org/abs/1412.3428), §§5–6. Their construction of two-dimensional quotient configurations and their Veronese rigidity theorem are particularly relevant to the flag inequality below.

The issue here differs from strict concavity or analyticity of growth indicators in the **interior** of a limit cone. Such results alone do not preclude an invariant measure of positive entropy on a proper supporting face.

The key new ingredient in my argument is that positive entropy, combined with the algebraicity of the flag varieties, forces a semisimple algebraic structure on the conditional endpoint configurations of a calibrated measure.

## 3. Coding and the exchange inequality

I first establish the common dynamical framework.

Choose a Markov coding of the auxiliary hyperbolic geodesic flow. After passing to an edge presentation and refining the coding, we can work with an invertible finite-alphabet shift
\[
 (\Sigma,T,\nu)
\]
with positive entropy, together with a locally constant cocycle \(g(x)\in\Gamma\), depending on the present edge.

We suppress the roof function in the notation. All average lengths in this model differ from the flow averages by the same positive factor.

In chosen compact lifts of the sections we have endpoints
\[
 p(x),f(x)\in\partial_\infty\Gamma,
\]
where \(p\) is past measurable and \(f\) is future measurable. They satisfy
\[
 (p(Tx),f(Tx))=g(x)(p(x),f(x)).
 \tag{6}
\]
Here the convention is that the cocycle recenters the forward-moving geodesic.

The endpoint maps are exponentially approximable by finite past and future words, respectively.

Write \(P,F\) also for their images in the product of flag varieties.

The standard coding facts being used are Bowen's Markov coding for hyperbolic flows, the finite-to-one suspension coding, and the usual entropy formula for a suspension.

A positive-entropy ergodic flow measure admits a positive-entropy ergodic lift of this kind.

### 3.1. Conditional nonatomicity

Let \(\mathcal F\) be the future sigma-algebra and \(\mathcal P\) the strict past sigma-algebra.

The conditional distribution of the past sequence given the future has no atoms. Indeed, the conditional Shannon–McMillan theorem gives
\[
 -\frac1n\log\nu(X_{-n}^{-1}\mid\mathcal F)
 \longrightarrow h_\nu>0
\]
almost surely. The analogous assertion holds in the other direction.

The same holds for the endpoint distributions. To see the slight extra point here, fix a past and future endpoint in a compact section lift. The corresponding geodesic meets the compact lift in a bounded time interval. Finite-to-one suspension coding and a positive lower bound on return times give only finitely many codes with these endpoints.

Consequently, conditioning on an entire future still leaves a nonatomic past endpoint distribution, and conversely.

Denote these conditional distributions by
\[
 \lambda_F(dp),\qquad \eta_P(df),
\]
where the subscripts denote complete symbolic futures or pasts when necessary.

### 3.2. Fundamental weight pairings

For each ambient simple root \(a\), take the irreducible proximal representation of fundamental highest weight \(\omega_a\). Passing to the simply connected cover, or using a positive integral multiple of the weight, makes this well-defined when needed.

An attracting flag \(F\) determines a highest-weight line \(v_a(F)\), and an opposite flag \(P\) determines a covector \(\phi_a(P)\).

For transverse flags,
\[
 \phi_a(P)v_a(F)\ne0.
\]

For two endpoint pairs define
\[
 R_a(P,F;Q,G)=
 \frac{\phi_a(P)v_a(G)\,\phi_a(Q)v_a(F)}
 {\phi_a(P)v_a(F)\,\phi_a(Q)v_a(G)}.
 \tag{7}
\]

In type \(A\), these are precisely the ratios of determinant pairings between \(k\)-planes and complementary \((d-k)\)-planes.

Write the supporting functional in the fundamental-weight basis,
\[
 H=\sum_a c_a\omega_a.
\]
All subsequent calculations are with weights evaluated on Jordan projections.

### Lemma 1 — Exchange inequality

For any two supported lifted endpoint pairs for which the four relevant pairings are transverse,
\[
 \boxed{\sum_a c_a\log |R_a(P,F;Q,G)|\geq0.}
 \tag{8}
\]

This also holds between arbitrary deck translates of such pairs.

**Proof.** Let \(A(x)\) be the real Hölder cocycle observable whose periods are \(H\). Its integral is zero.

By Atkinson's recurrence theorem for a zero-mean real cocycle over an ergodic transformation, almost every \(x\) has return times \(n_j\to\infty\) such that
\[
 T^{n_j}x\longrightarrow x,\qquad
 S_{n_j}A(x)\longrightarrow0.
\]

In the original, unrecentered direction, let \(\gamma_j\) be the resulting long deck displacement.

In each fundamental representation, the dominated splitting with respect to the initial and terminal flag pairs gives, after normalizing by the expanding scalar,
\[
 \rho_a(\gamma_j)\ \longrightarrow\
 \frac{v_a(F)\phi_a(P)}{\phi_a(P)v_a(F)}
\]
projectively, with the normalizing logarithm given by the weight cocycle up to \(o(1)\). This follows directly by writing the cocycle in adapted frames. The frames at the returns converge to the initial frames, and all other weights are exponentially smaller.

In particular \(H(\gamma_j)\to0\).

Do this for another recurrent point with endpoint pair \((Q,G)\), obtaining \(\delta_j\). The nonzero eigenvalue of the product of the two limiting rank-one projections is exactly (7). Thus
\[
 H(\gamma_j\delta_j)
 =
 H(\gamma_j)+H(\delta_j)
 +\sum_a c_a\log |R_a|+o(1).
\]
Nonnegativity on group elements proves (8).

The recurrent points used here have full measure. Continuity extends the inequality to their support on the transverse locus. Conjugating either sequence proves the assertion about translates. \(\square\)

In particular, this step does not require a symbolic concatenation theorem for arbitrary pairs of supported words.

## 4. An entropy lemma for conditional algebraic spans

This is the step that most simplifies the proposed argument.

Choose a finite-dimensional projective embedding of the product of flag varieties by tensoring the fundamental flag embeddings. For the past flags use the covector embeddings,
\[
 Z(P)=\bigotimes_a\phi_a(P).
 \tag{9}
\]

Let
\[
 E(F)=\operatorname{span}\{Z(P):P\in\operatorname{supp}\lambda_F\}.
 \tag{10}
\]
The notation for the span of projective lines means their vector-space span.

### Lemma 2 — The conditional span is measurable from either side

There is a version of \(E\) which is both future measurable and past measurable. It is equivariant:
\[
 E(Tx)=g(x)E(x)\quad\text{almost surely}.
 \tag{11}
\]

**Proof.**

First, the conditional past distribution at \(Tx\), after forgetting the particular edge at time zero of \(x\), is a mixture of conditional distributions. One of these is the translate by \(g(x)\) of the past distribution at \(x\).

It follows that
\[
 g(x)E(x)\subseteq E(Tx).
\]
Stationarity of the dimension gives equality almost surely. Ergodicity makes the dimension a constant \(r\).

We next prove a small-information estimate.

Embed the Grassmannian into a bounded Euclidean space using orthogonal projection matrices, and let \(Q_n\) be a mesh-\(e^{-Cn}\) quantization of \(E\), for any fixed \(C>0\). I claim
\[
 H_\nu(Q_n)=o(n).
 \tag{12}
\]
Here the \(H_\nu\) on the left is Shannon entropy.

Conditionally on the future draw \(k\) independent pasts. Let \(B_j\) denote their length-\(m\) past blocks.

Their conditional independence gives
\[
 \begin{aligned}
 I(\mathcal F;B_1,\ldots,B_k)
 &\le \sum_{j=1}^k I(\mathcal F;B_j)\\
 &=k\bigl(H_m-mh_\nu\bigr)=o(m)
 \end{aligned}
 \tag{13}
\]
for fixed \(k\), where \(H_m\) is the unconditioned block entropy.

For any \(\delta>0\), choose \(k\) sufficiently large that these \(k\) past flag tensors span \(E\) with probability greater than \(1-\delta\). This is possible by the definition of the support span. Decreasing the good probability slightly, we can require a uniform positive lower bound on the \(r\)-th singular value of the sample matrix.

Take \(m=Kn\) with \(K\) sufficiently large. Exponential approximation of the endpoint map by its prefix now recovers the span to \(o(e^{-Cn})\) on the good event, using the top \(r\) singular directions.

The corresponding quantized value lies in a bounded number of cells. On the bad event there are at most \(e^{O(n)}\) possibilities. Accordingly,
\[
 \begin{aligned}
 H_\nu(Q_n)
 &\le I(\mathcal F;B_1,\ldots,B_k)
       +H_\nu(Q_n\mid B_1,\ldots,B_k)\\
 &\le o(n)+O(1)+O(\delta n).
 \end{aligned}
\]
First let \(n\to\infty\), then \(\delta\to0\). This proves (12).

Now use the equivariance. Let \(L\) be a bound for the Lipschitz constants of the finitely many Grassmannian actions in (11), and choose \(C>\log L\).

Fix any finite partition \(\mathcal B\) of the Grassmannian whose boundary has zero \(E_*\nu\)-measure.

From \(Q_n\) and the symbols \(X_0,\ldots,X_{i-1}\), one can approximate \(E(T^ix)\), uniformly for \(0\le i<n\), with error tending to zero. Indeed the initial error is at most \(O(e^{-Cn})\), and the amplification is at most \(L^n\).

Thus, uniformly for these \(i\), the error probability for predicting \(\mathcal B(E(T^ix))\) tends to zero. The finite-partition entropy error is \(o(1)\).

By the chain rule,
\[
 \begin{aligned}
 nh_\nu-o(n)
 &\le H_\nu(X_0^{n-1}\mid\mathcal P,Q_n)\\
 &\le\sum_{i=0}^{n-1}
 H_\nu(X_i\mid X_{-\infty}^{i-1},
                  \mathcal B(E(T^ix)))+o(n)\\
 &=nH_\nu(X_0\mid\mathcal P,\mathcal B(E))+o(n).
 \end{aligned}
\]
The first inequality used (12).

It follows, on taking refining partitions, that
\[
 H_\nu(X_0\mid\mathcal P,E)
 =H_\nu(X_0\mid\mathcal P)=h_\nu.
 \tag{14}
\]

Therefore \(X_0\) is conditionally independent of \(E\) given the past. By equivariance and invertibility, knowing \(E\) and the symbols before time \(i\) is equivalent to knowing \(E(T^ix)\) and these symbols. Apply (14) successively to obtain conditional independence of the entire future and \(E\) given the past.

But \(E\) is future measurable. For any measurable event \(D\) in the range of \(E\), this implies
\[
 \mathbf 1_{\{E\in D\}}
 =\nu(E\in D\mid\mathcal P)
 \quad\text{almost surely}.
\]
Hence \(E\) is past measurable. \(\square\)

Two features are worth emphasizing.

* This proof gives exact past measurability, whereas small information dimension by itself only gives approximate matches.
* It uses the entropy of the quantized initial state and equivariance under the finite symbolic cocycle. It does not require the entire process of spans to be a zero-entropy factor.

One could apply the lemma simultaneously to all Veronese degrees to obtain the same conclusion for the conditional Zariski closure. In the argument below a single tensor embedding suffices.

## 5. The Lie algebra forced by the conditional span

I give the argument for general split groups. The type \(A\) interpretation is especially transparent.

Work in the product group, complexifying the Lie algebras for the root-space arguments if necessary. Let
\[
 \mathfrak s=\operatorname{Lie}\operatorname{Stab}(E).
\]
This is an algebraic Lie algebra.

Fix a typical actual pair \((P,F)\). Choose coordinates in which \(F\) is the standard positive flag and \(P\) the standard negative flag. Denote the ambient Cartan and opposite nilpotent algebras by
\[
 \mathfrak a,\quad\mathfrak n^+,\quad\mathfrak n^-.
\]

Let \(D\in\mathfrak a\) be defined by
\[
 a(D)=L_a(\nu)>0
 \qquad(a\in\mathcal I).
 \tag{15}
\]
The strict positivity follows from the Anosov property.

### 5.1. The average Cartan element stabilizes the conditional span

We have
\[
 D\in\mathfrak s.
 \tag{16}
\]

Here is the Plücker recurrence argument in detail.

Trivialize the flag pair by measurable adapted frames in relatively compact coordinate charts. The cocycle between these frames lies in the common stabilizer of the two flags, which is the split Cartan times a finite group in the split case.

The logarithmic Cartan displacement per iterate converges to \(D\), up to the sign dictated by recentering. The same choice of sign is used for all weights.

Represent \(E\) by its Plücker line and decompose a representative into Cartan weight components:
\[
 z=\sum_\chi z_\chi.
\]
Take recurrence times at which the flag pair, chosen frame and span return arbitrarily close to their initial values. This is ordinary Poincaré recurrence in the space carrying these measurable data.

If \(z_\chi\) and \(z_\psi\) are both nonzero, the ratio of their norms returns arbitrarily close to its original value. Its logarithm divided by the return time converges to
\[
 \pm(\chi-\psi)(D).
\]
Consequently \(\chi(D)=\psi(D)\).

All nonzero components have the same weight on \(D\). The Plücker line, and hence \(E\), is invariant under \(\exp(tD)\).

By disintegration the same reasoning gives
\[
 D(Q,F)\in\mathfrak s
 \quad\text{for }\lambda_F\text{-almost every }Q.
 \tag{17}
\]
Here \(D(Q,F)\) is the regular element with the same prescribed simple-root values in the Cartan of the pair \((Q,F)\).

Lemma 2 gives the additional, crucial assertion
\[
 D(P,G)\in\mathfrak s
 \quad\text{for }\eta_P\text{-almost every }G.
 \tag{18}
\]
All these statements extend to the respective conditional supports wherever the pairs remain transverse.

### 5.2. Unipotents belong to the stabilizer

Let \(u\in N^+\) be the unique upper unipotent element taking \(P\) to \(Q\), keeping \(F\) fixed. Then
\[
 D(Q,F)=\operatorname{Ad}(u)D.
\]
Equations (16)–(17) imply
\[
 \log u\in\mathfrak s\cap\mathfrak n^+.
 \tag{19}
\]

For completeness, this implication follows from regularity and triangularity.

Write \(U=\log u\) and
\[
 B=\operatorname{Ad}(\exp U)D-D.
\]
On the positive nilpotent algebra,
\[
 B=-\operatorname{ad}(D)U+
 \tfrac12[U,[U,D]]+\cdots.
\]
Decompose using the positive eigenvalues of \(\operatorname{ad}D\), in increasing order. At eigenvalue \(s\), the equation reads
\[
 B_s=-sU_s+\text{a polynomial in components with eigenvalues below }s.
\]
The Lie algebra \(\mathfrak s\) is invariant under \(\operatorname{ad}D\) and therefore under its spectral projections. Induction gives \(U_s\in\mathfrak s\).

The same argument using (18) gives
\[
 \log v\in\mathfrak s\cap\mathfrak n^-
 \quad\text{if }vF=G,\quad v\in N^-,
 \tag{20}
\]
for the conditional future variation.

Denote these two nilpotent subalgebras by \(\mathfrak s^+\) and \(\mathfrak s^-\).

### 5.3. The use of positivity

Here is the precise boundary-curve property needed in the proof.

> In the coordinates of any transverse boundary pair, the unipotent taking one member to a third distinct boundary flag has nonzero projection to every simple root coordinate of the corresponding nilpotent group.

For Hitchin representations this follows from positivity of triples. In type \(A\), it says that all first superdiagonal entries of the upper unipotent, or all first subdiagonal entries of the lower unipotent, are nonzero.

A positive triple is represented, up to the usual choice of signs and opposite flags, by a totally positive unipotent. In a reduced-word factorization its simple coordinates are sums of positive parameters.

By conditional nonatomicity there are past and future variations distinct from the initial endpoint. Thus \(\mathfrak s\) contains elements
\[
 U^+\in\mathfrak n^+,\qquad U^-\in\mathfrak n^-
 \tag{21}
\]
with **all** simple coordinates nonzero.

Both are regular nilpotent elements of the ambient semisimple Lie algebra.

### 5.4. Semisimplicity

The algebra \(\mathfrak s\) is semisimple.

Here is a convenient argument which avoids a classification of possible Hitchin Zariski closures.

Let \(R_u\) be the unipotent radical of the identity component of the complex algebraic stabilizer. It is normalized by \(\exp(tU^+)\). Their product is a connected unipotent group, and so is contained in some Borel subgroup.

A regular nilpotent lies in the nilpotent radical of a unique Borel. For \(U^+\) this is the standard positive Borel. Hence \(R_u\) is contained in that Borel. Applying the same argument to \(U^-\) puts \(R_u\) in the opposite Borel. Their intersection is a torus, which contains no nontrivial connected unipotent group.

The stabilizer is therefore reductive.

Its Lie center commutes with \(D\), so is contained in the ambient Cartan because \(D\) is regular. Commuting also with \(U^+\), whose simple coordinates are all nonzero, forces every ambient simple root to vanish on the center. Thus the center is zero.

This proves semisimplicity.

Set
\[
 \mathfrak t=\mathfrak s\cap\mathfrak a.
\]
It is a Cartan subalgebra of \(\mathfrak s\). Indeed it is the centralizer of \(D\) in \(\mathfrak s\), is toral, and contains a regular element. The positive system is determined by \(D\).

Let \(\Pi_{\mathfrak s}\) denote its simple roots.

### 5.5. Restriction of ambient simple roots

For each ambient simple root \(a\), the restriction \(a|_{\mathfrak t}\) is a simple root of \(\mathfrak s\).

To prove this, projection to the ambient \(a\)-root coordinate is nonzero on \(\mathfrak s^+\) by (21). That projection is a \(\mathfrak t\)-weight map. Therefore \(a|_{\mathfrak t}\) is a positive root of \(\mathfrak s\).

It cannot be a nonsimple positive root. The root space of any nonsimple positive root lies in
\[
 [\mathfrak s^+,\mathfrak s^+]\subseteq
 [\mathfrak n^+,\mathfrak n^+].
\]
The latter space has zero projection to every ambient simple-root coordinate.

Thus we obtain a map
\[
 \pi:\mathcal I\longrightarrow\Pi_{\mathfrak s},
 \qquad a|_{\mathfrak t}=\pi(a).
 \tag{22}
\]

It is onto. Every positive root of \(\mathfrak s\) occurring in its inclusion in the ambient algebra is the restriction of an ambient positive root, hence a sum of the roots in (22). A simple root in that sum must occur by itself.

Already we know
\[
 \pi(a)=\pi(b)\quad\Longrightarrow\quad
 L_a(\nu)=L_b(\nu).
 \tag{23}
\]

There is a useful consequence for fundamental weights as well:
\[
 \omega_a|_{\mathfrak t}
 =m_a\varpi_{\pi(a)},\qquad m_a>0,
 \tag{24}
\]
where \(\varpi_\beta\) are the fundamental weights of \(\mathfrak s\).

Indeed a simple root vector of \(\mathfrak s\) for \(\beta\) can have components only in ambient simple-root spaces restricting to \(\beta\). Higher ambient roots restrict to sums of at least two simple roots. The negative simple vector for \(\beta\ne\pi(a)\) consequently kills the highest-weight vector of the ambient fundamental representation of weight \(\omega_a\). Its \(\beta\)-coroot pairing is zero. The pairing for \(\pi(a)\) is positive, by the nonzero corresponding simple-root projection and the fundamental-weight root string.

This establishes (24).

No classification of irreducible subalgebras is being used here. In particular, a rank-one principal subgroup, a symplectic subgroup, or an exceptional proper subgroup can arise without changing the argument.

## 6. The supporting functional vanishes on the conditional Cartan

This is the central step.

### 6.1. Choosing two close futures with the same past

Choose a compact Lusin set of arbitrarily large measure on which
\[
 F\longmapsto\lambda_F
\]
is continuous in the weak topology, and on which the almost-everywhere identities above hold.

Disintegrate with respect to the past. For a typical past and typical point in this set, nonatomicity of the conditional future allows a sequence of distinct future endpoints
\[
 F_j\longrightarrow F
\]
with exactly the same symbolic past, remaining in the Lusin set.

In particular,
\[
 E(F_j)=E(F)
 \tag{25}
\]
exactly, by Lemma 2.

The flags \(F_j=v_jF\) satisfy
\[
 v_j\in\exp\mathfrak s^-,
 \qquad v_j\longrightarrow1,
\]
and all their ambient simple coordinates are nonzero.

For any \(Q\in\operatorname{supp}\lambda_F\), choose
\[
 Q_j\in\operatorname{supp}\lambda_{F_j},
 \qquad Q_j\longrightarrow Q,
\]
using weak convergence. We can take these points in the full-measure sets on which the preceding identities hold.

Write
\[
 Q=uP,\qquad Q_j=u_jP.
\]

We have \(u\in\exp\mathfrak s^+\) by (19), and also \(u_j\in\exp\mathfrak s^+\) when \(j\) is sufficiently large.

For the latter assertion, first use (19) relative to \((P,F_j)\). It puts \(Q_j\) in the orbit of \(P\) under the positive unipotent of \(\mathfrak s\) determined by \(F_j\). Since \(v_j\) belongs to the stabilizer and fixes \(P\), this orbit is a translate of the original positive unipotent orbit. Near \(Q\), the big-cell decomposition in the stabilizer then gives the assertion in the original chart. Equivalently, in the flag variety of the stabilizer, the open orbit of its original positive unipotent is precisely the set transverse to the original positive flag in that orbit.

Thus all matrices needed below belong to the same semisimple group locally.

### 6.2. Matrix coefficients and Gauss decomposition

Normalize the highest-weight vectors and past covectors relative to the fixed pair \((P,F)\), writing \(v_a^0,\phi_a^0\) with \(\phi_a^0v_a^0=1\).

For \(u\in N^+\) and \(v\in N^-\) set
\[
 D_a(u,v)=\phi_a^0\,u^{-1}v\,v_a^0.
 \tag{26}
\]
The notation \(\rho_a\) on the group actions is suppressed.

The normalization gives
\[
 D_a(u,1)=D_a(1,v)=1.
\]

The exchange ratio for the pair \((P,F),(uP,vF)\) is \(1/D_a(u,v)\). For the pair \((uP,F),(P,vF)\) it is \(D_a(u,v)\).

Consequently Lemma 1 gives
\[
 \sum_a c_a\log |D_a(u_j,v_j)|\le0,\qquad
 \sum_a c_a\log |D_a(u,v_j)|\ge0.
 \tag{27}
\]

Near \(v=1\), use the Gauss decomposition in the stabilizer
\[
 u^{-1}v=n_-\exp A(u,v)n_+,
 \qquad A(u,v)\in\mathfrak t.
\]
It agrees with the ambient Gauss decomposition, by uniqueness.

The highest-weight coefficient formula gives
\[
 \log |D_a(u,v)|=\omega_a(A(u,v)).
 \tag{28}
\]
In the complexified argument take local logarithms, or their real parts for actual real flags.

By (24),
\[
 \sum_a c_a\log |D_a(u,v)|
 =
 \sum_{\beta\in\Pi_{\mathfrak s}}
 B_\beta\,\varpi_\beta(A(u,v)),
 \qquad
 B_\beta=\sum_{\pi(a)=\beta}c_am_a.
 \tag{29}
\]

The important point is that any class with \(B_\beta=0\) has disappeared **exactly**, before a first-order approximation is taken.

### 6.3. A uniform first-order estimate

For a simple root \(a\), denote the corresponding unipotent coordinates by \(s_a(u)\) and \(t_a(v)\), using compatible root vectors.

For the specific variations \(v_j\) coming from the boundary curve,
\[
 \log D_a(u,v_j)
 =-\kappa_a s_a(u)t_a(v_j)+o(|t_a(v_j)|),
 \qquad \kappa_a>0,
 \tag{30}
\]
uniformly for \(u\) in compact subsets of the positive unipotent group.

I spell out why the error is relative to the individual coordinate \(t_a\). This matters when the average root lengths are different.

In type \(A\), the unipotent \(v_j\) is totally positive up to diagonal signs. Its lower entries satisfy
\[
 |(v_j)_{ba}|
 \le C\prod_{k=a}^{b-1}|(v_j)_{k+1,k}|,
 \qquad b>a.
 \tag{31}
\]
One can derive this from the two-by-two minors. There is also a convenient general-group proof of the corresponding estimate.

Use exponential coordinates in \(N^-\), indexed by positive roots \(\delta=\sum_a n_a a\). Under Cartan change of frame the ratio
\[
 \frac{|(\log v)_{-\delta}|}
 {\prod_a |t_a(v)|^{n_a}}
 \tag{32}
\]
is invariant.

A surface group acting cocompactly on \(\mathbb H^2\) acts cocompactly on its space of ordered triples of distinct boundary points. Recenter the triple \((P,F,F_j)\) to a compact set of distinct triples. In adapted frames all the simple coordinates there are bounded away from zero by positivity. The other coordinates are uniformly bounded. This proves a uniform bound for (32).

In a fundamental representation the only first-order term produced from the highest-weight line by a negative simple root is the one for \(a\). Its pairing with \(\phi_a^0u^{-1}\) gives \(-\kappa_as_a(u)t_a(v)\).

Every other nonconstant contributing monomial has weight whose root expansion contains \(a\), and has total degree at least two in simple-root coordinates, by (32). Equivalently, setting all negative-root components involving \(a\) to zero puts \(v\) in the parabolic fixing that highest-weight line.

This proves (30), including the relative error, with the other coordinates tending to zero at arbitrary rates.

### 6.4. The first-order contradiction

Suppose some \(B_\beta\ne0\). For each such \(\beta\), choose an ambient representative \(a_\beta\) with \(\pi(a_\beta)=\beta\).

Equation (29) allows the expression in (27) to be written exactly as
\[
 \sum_{\beta:B_\beta\ne0}
 \frac{B_\beta}{m_{a_\beta}}
 \log D_{a_\beta}(u,v).
 \tag{33}
\]

Let
\[
 r_j=\max_{\beta:B_\beta\ne0}
 |t_{a_\beta}(v_j)|>0.
\]
Pass to a subsequence such that
\[
 \frac{t_{a_\beta}(v_j)}{r_j}\longrightarrow d_\beta.
\]
At least one \(d_\beta\) has absolute value one.

Apply (30) to the two inequalities (27), divide by \(r_j\), and use \(u_j\to u\). The limits of the two expressions are identical, with opposite weak signs. Therefore
\[
 \sum_{\beta:B_\beta\ne0}
 \frac{B_\beta\kappa_{a_\beta}}{m_{a_\beta}}\,
 d_\beta s_{a_\beta}(u)=0
 \tag{34}
\]
for every \(uP\) in the conditional support.

Now use the definition of \(E\).

In the chart opposite \(F\), each \(s_a(u)\) is a ratio of two linear coordinates of the \(a\)-th past flag embedding. The denominator is its extremal weight coordinate. In type \(A\), these are the appropriate Plücker coordinates.

Thus (34), after multiplying by the product of the denominators in the tensor (9), is a **linear equation on \(Z(uP)\)**.

It consequently vanishes on \(E\). Since the stabilizer preserves \(E\) and \(Z(P)\in E\), it vanishes on every
\[
 uP,\qquad u\in\exp\mathfrak s^+.
\]

But the functions \(s_{a_\beta}\) on this group are independent. Their differentials are nonzero on the respective distinct simple-root spaces of \(\mathfrak s\), and zero on the others. This follows directly from (22).

Equation (34) is impossible, because at least one of its coefficients is nonzero.

We conclude that every \(B_\beta=0\). By (29),
\[
 H|_{\mathfrak t}=0.
 \tag{35}
\]

Finally express \(H\) back in simple-root coordinates. By (22),
\[
 0=H|_{\mathfrak t}
  =\sum_{\beta\in\Pi_{\mathfrak s}}
        \left(\sum_{\pi(a)=\beta}h_a\right)\beta.
\]
The simple roots of a semisimple algebra are independent. Hence
\[
 \sum_{\pi(a)=\beta}h_a=0
 \qquad\text{for every }\beta.
\]

Together with (23), this proves Theorem A. \(\square\)

### What this says about the proposed proof

The draft's basic mechanism is sound. The particularly delicate parts were the passage from small information to exact algebraic restrictions, and the treatment of coordinates whose exponentially different displacements disappear in a normalization.

Lemma 2 resolves the first point.

The exact cancellation in the smaller semisimple group in (29) resolves the second. A first-order argument without that cancellation could lose the slower classes completely.

In rank one the semisimple algebra is a subdirect product of copies of \(\mathfrak{sl}_2\) connected by graph isomorphisms. Its simple-root classes are precisely the algebraic version of the parallel classes proposed in the question.

## 7. Entropy and growth consequences

### 7.1. From ergodic contacts to all contacts

If \(H\ge0\) on periodic orbits, it is nonnegative on all invariant measures by periodic approximation.

If \(H(\mu)=0\), every component of its ergodic decomposition is a contact almost surely. Entropy is affine on this decomposition.

Therefore, if \(H(\mathbf1)\ne0\), every contact measure has zero entropy.

The same holds whenever the coefficient vector has no partition into nonempty zero-sum classes.

### 7.2. Two simple-root lengths

I use the simple-root entropy-one fact. For the ordinary Hitchin components of \(\mathrm{PSL}_d\) it is the Potrie–Sambarino theorem cited above.

For completeness, the following argument gives the needed normalization more generally for the split positive setting used here.

Fix a boundary pole \(p\). In the opposite big cell of \(\xi(p)\), the boundary curve has a simple unipotent coordinate \(c_a\) for each simple root. The difference of coordinates between \(x,y\) is the simple coordinate of the unipotent between their flags. It is nonzero for \(x\ne y\), and continuity makes \(c_a\) strictly monotone on the boundary interval.

Its Stieltjes measure is uniformly comparable across overlapping compact charts. To verify this, project the flag variety to the maximal parabolic variety for \(a\). In a compact chart the simple coordinate is a smooth function of that projection, giving one inequality. For the converse, delete from the logarithm of the relative unipotent every root component involving \(a\). The remaining element fixes the appropriate fundamental line. Estimate (32) bounds the difference from the original element by \(C|c_a(y)-c_a(x)|\). This gives the reverse inequality.

In local Hopf coordinates on the geodesic flow, take the product of this Stieltjes measure in the future coordinate and smooth positive measures in the past and time coordinates. A finite patching gives a finite measure \(m\) with comparable local boxes.

Let \(A_a(v,T)\) denote the simple-root cocycle in adapted frames. For sufficiently small fixed \(\epsilon\), the hyperbolic Bowen balls satisfy
\[
 m(B_T(v,\epsilon))\asymp_\epsilon
 \exp(-A_a(v,T)).
 \tag{36}
\]

Indeed, in compact lifted coordinates a Bowen ball has past and time sizes comparable to \(\epsilon\), while its future angular size is comparable to \(\epsilon e^{-T}\). After recentering at time \(T\), that future interval has uniformly positive and bounded size. Its simple-coordinate size is bounded above and below by positive constants depending on \(\epsilon\), by compactness and strict monotonicity. The change of adapted frame scales the simple coordinate exactly by \(\exp(-A_a(v,T))\).

A maximal Bowen-separated set gives a cover by its Bowen balls and a disjoint collection at half the radius. Equation (36) shows that the pressure of the negative simple-root observable is zero.

Now suppose \(\ell_a\ge\ell_b\) with both simple-root pressures zero. For the equilibrium state \(\mu_a\) of the negative \(a\)-observable,
\[
 0=h_{\mu_a}-L_a(\mu_a)
 \le h_{\mu_a}-L_b(\mu_a)\le0.
\]
Thus there is a common equilibrium state. The Gibbs property, or the standard equality case of thermodynamic formalism, implies that the two observables are Livšic cohomologous, giving identical marked periods.

In particular, distinct simple-root period functions cannot dominate each other with constant one. Their extremal ratios lie strictly on opposite sides of one.

Theorem A then shows that each extremal contact has zero entropy.

The same pressure argument also proves the useful statement
\[
 \ell_a\ge\sum_j t_j\ell_{b_j},\qquad
 t_j>0,\quad\sum_jt_j=1
 \ \Longrightarrow\
 \ell_a=\ell_{b_j}\ \text{as marked periods for every }j.
 \tag{37}
\]
Apply the pressure inequalities to the equilibrium state of \(-\ell_a\) term by term.

### 7.3. A single Hitchin \(\mathrm{SL}_3\)

There is an especially short independent consequence here.

Write a supporting functional as
\[
 H=h_1\alpha_1+h_2\alpha_2.
\]
Theorem A would force \(h_1+h_2=0\) for a positive-entropy contact. But inversion interchanges \(\alpha_1\) and \(\alpha_2\). Consequently
\[
 H(\gamma^{-1})=-H(\gamma).
\]
Nonnegativity would imply \(H\equiv0\) on the entire cone.

This contradicts the face being proper relative to the span of the cone.

Thus **all proper extremal slopes of a single Hitchin \(\mathrm{SL}_3\) representation have zero entropy**.

### 7.4. Counting almost-contact periods

Here is a precise counting consequence. Write \(\ell_0\) for the auxiliary hyperbolic length. If all contact measures of \(H\) have zero entropy, then
\[
 \lim_{\epsilon\downarrow0}\limsup_{T\to\infty}
 \frac1T\log
 \#\left\{
 [\gamma]:
 \ell_0(\gamma)\le T,\quad
 0\le H(\gamma)\le\epsilon\ell_0(\gamma)
 \right\}\le0.
 \tag{38}
\]

One can prove this by the upper large-deviations bound for periodic orbits of an Anosov flow. There is also a direct entropy proof.

If the left side were positive, choose exponentially many distinct periodic orbits, in narrow length windows, with \(\epsilon\to0\). For small fixed Bowen scale their representatives can be chosen separated, after a bounded subdivision of the length windows. This follows from expansivity, or from lifting close periodic segments of almost equal length and observing that their deck transformations must agree.

Take the uniform distribution on representatives and average it in time. The standard separated-set proof of the variational principle, using a partition of diameter smaller than the separation scale and then fixed-length blocks, gives an invariant limiting measure of positive entropy. Its \(H\)-integral is zero, a contradiction.

The corresponding assertion holds for Cartan growth on a face. Indeed, long deck displacements from a fixed basepoint are coded by geodesic segments whose Cartan vectors differ from the integrated vector observable by \(O(1)\). This is the compact-frame consequence of the Anosov splitting. Distinct displacements in a sufficiently narrow length shell give uniformly bounded multiplicity at a fixed Bowen scale, by properness of the deck action.

The same entropy argument therefore applies to their growth.

In particular, in the terminology of Canary–Kim, the growth indicator vanishes on any supported face excluded by (3). It also vanishes on the entire relative boundary of the single non-Fuchsian \(\mathrm{SL}_3\) cone.

The argument concerns shrinking **conical** neighborhoods as in their definition. It makes no claim about finer asymptotics in tubes.

---

## 8. A flag Ptolemy inequality

I now prove the geometric fact behind the stronger subsurface theorem.

Let \(x,y,z,w\) be cyclically ordered distinct points of the boundary of a Hitchin representation into \(\mathrm{PSL}_d\). Use the same letters for their flags.

Choose compatible volume elements in all their flag subspaces. Write
\[
 [i,j,k,l]=
 \left|\det(x^i,y^j,z^k,w^l)\right|,
 \qquad i+j+k+l=d.
\]
All these determinants are nonzero by the Frenet property.

Write
\[
 D_k(x,y)=|\det(x^k,y^{d-k})|
\]
and set \(N=\binom{d+1}{3}\). Define
\[
 \begin{aligned}
 A&=\left(
 \prod_{k=1}^{d-1}
 \frac{D_k(x,y)D_k(z,w)}
      {D_k(x,z)D_k(y,w)}
 \right)^{1/N},\\
 B&=\left(
 \prod_{k=1}^{d-1}
 \frac{D_k(y,z)D_k(w,x)}
      {D_k(x,z)D_k(y,w)}
 \right)^{1/N}.
 \end{aligned}
 \tag{39}
\]
Both expressions are independent of the chosen decorations.

### Proposition 3 — Positive flag Ptolemy inequality

For every such quadruple,
\[
 \boxed{A+B\le1.}
 \tag{40}
\]

Equality holds precisely when, up to a projective transformation, the four flags are the osculating flags of four points of a rational normal curve, with the indicated cyclic projective cross ratio.

**Proof.**

For every four-index \(t=(i,j,k,l)\) of total degree \(d-2\), take the quotient by
\[
 x^i+y^j+z^k+w^l.
\]
It is two-dimensional. The next line of each of the four flags gives a quadruple of distinct projective points in that quotient.

The Plücker relation in the quotient yields
\[
 r_t+s_t=1,\qquad r_t,s_t>0,
 \tag{41}
\]
where, writing \(e_x,e_y,e_z,e_w\) for the four coordinate increments,
\[
 r_t=\frac{[t+e_x+e_y][t+e_z+e_w]}
 {[t+e_x+e_z][t+e_y+e_w]},
\]
and
\[
 s_t=\frac{[t+e_y+e_z][t+e_w+e_x]}
 {[t+e_x+e_z][t+e_y+e_w]}.
\]
The signs are fixed by positivity. Alternatively, they follow by continuity from the principal Fuchsian locus, since none of these minors vanishes along a Hitchin deformation.

There are \(N\) such indices.

Multiplying the first ratios gives exactly \(A^N\), and multiplying the second gives \(B^N\). To check the cancellation, an interior determinant whose index has at least three nonzero entries appears equally often in numerator and denominator. An index with precisely two nonzero entries survives with exponent \(+1\) or \(-1\) on the appropriate edges. These are the factors of (39).

Hölder's inequality now gives
\[
 A+B=
 \left(\prod_t r_t\right)^{1/N}
 +\left(\prod_t s_t\right)^{1/N}
 \le\prod_t(r_t+s_t)^{1/N}=1.
\]
Equality is equivalent to all \(r_t\) having one common value \(r\).

It remains to prove the equality characterization.

For a principal quadruple of the prescribed cross ratio \(r\), every quotient has the same cross ratio \(r\). This follows from the confluent Vandermonde determinant formula for osculating flags. It also follows by identifying the quotient of the rational normal curve by an osculating point with the rational normal curve of one degree less.

We show by induction on \(d\) that a positive quadruple with every \(r_t=r\) is projectively equivalent to that principal quadruple.

For \(d=2\) this is exactly the classification of four projective points by cross ratio.

For the induction step put \(x,z\) in standard opposite position and normalize \(y^1\) to have coordinates \((1,\ldots,1)\). Make the same normalization for the principal comparison quadruple. All entries required for this normalization are nonzero by Frenet directness.

Project along \(x^1\). The induced flags in dimension \(d-1\) have quotient cross ratios indexed by \(t+e_x\), hence all equal to \(r\). The induction hypothesis identifies them with the projected principal quadruple. The identification fixes the standard opposite flags and the normalized line with all coordinates one, so it is the identity in these coordinates.

Do the same along \(z^1\).

For any \(j\le d-2\), projection of \(y^j\) or \(w^j\) to the common middle coordinate space, quotienting by \(x^1+z^1\), is injective by Frenet directness. The two projections just determined specify its two missing coordinates as linear functions of its middle projection. Consequently they determine the entire subspace.

This recovers \(y^j,w^j\) for \(j\le d-2\).

Finally, in the two-dimensional quotient by \(y^{d-2}\), the three lines projected from \(x^1,z^1,w^1\) are already determined and distinct. The value \(r_{(d-2)e_y}\), with its cyclic sign, uniquely determines the remaining line \(y^{d-1}/y^{d-2}\). The same applies to \(w^{d-1}\).

This proves the induction and the equality characterization. \(\square\)

The array of two-dimensional quotient configurations here is closely related to the one used in Bucher–Burger–Iozzi's bounded Borel class argument. The real inequality (40) uses the ordinary two-dimensional Plücker relation and Hölder instead of a hyperbolic-volume bound.

### 8.1. The \(\mathrm{SL}_3\) interpretation

For \(d=3\) there is a short direct description.

The four lines are points \(P_i\) in a strictly convex projective domain, with the four supporting covectors \(\eta_i\). Normalize positive lifts in cyclic order so that
\[
 P_1+P_3=P_2+P_4,\qquad
 \eta_i(P_{i+2})=1.
\]
Each covector then has its two adjacent pairings of the form \(a_i,1-a_i\).

With the appropriate alternating choice of the \(a_i\),
\[
 A=\left(\prod_{i=1}^4a_i\right)^{1/4},
 \qquad
 B=\left(\prod_{i=1}^4(1-a_i)\right)^{1/4}.
\]
The inequality is immediate. Equality says all \(a_i\) agree. The four tangent flags then lie on a conic, with the prescribed projective cross ratio.

This is a concrete higher-rank replacement for the identity
\[
 \cos^2(\theta/2)+\sin^2(\theta/2)=1.
\]

### 8.2. Why ordinary Hilbert length in higher dimension is different

For \(d\ge4\), the analogous inequality using only the first and last fundamental weights does **not** hold on all positive flag quadruples.

Start with a principal quadruple. Change just the hyperplane of \(x\) by a sufficiently small covector perturbation fixing its values on the lines \(x,z,w\) while changing its value on \(y\). This is possible because four distinct rational-normal-curve lines are independent in dimension at least four. Adjust the intermediate subspaces of \(x\) while keeping its first line fixed. Positivity is open.

In the Hilbert pairing expression, one of the two quantities changes in either chosen direction and the other remains fixed. Starting at equality violates the proposed upper bound in one direction.

This is a counterexample at the level of positive configurations. I do not infer from it a counterexample realized by a closed-surface Hitchin representation. It explains why (4) is a particularly useful choice.

## 9. Proof of the common subsurface theorems

We prove Theorem C first. Theorem B will follow by specializing it.

### 9.1. Equality at every crossing

The Weyl-vector length (4) is symmetric under inversion. On the principal Cartan direction with every simple root equal to one,
\[
 \omega_k=\frac{k(d-k)}2,
 \qquad
 \sum_{k=1}^{d-1}k(d-k)=\binom{d+1}{3}.
\]
Consequently \(W_d(\mathbf1)=1\).

Theorem A applied to (5) therefore gives \(\sum b_i=1\).

For the moment only assume this coefficient identity and that the measure is a contact.

Take two transversely crossing lifted geodesics in its support. Orient them and list their endpoints in cyclic order as \(x,y,z,w\), with geodesics \(xz,yw\).

For each representation, the exchange inequality for the two choices of orientation of the second geodesic gives the two quantities \(2\log A_i\) and \(2\log B_i\) of (39). This follows by inserting the complementary-plane determinant pairings into (7), summing the fundamental weights, and using symmetry under \(k\leftrightarrow d-k\).

For the base metric \(X\), denote these by \(2\log A_0,2\log B_0\), with
\[
 A_0+B_0=1.
\]

The reversed orientation is legitimate because the observable \(H\) is symmetric. The flipped measure is also a contact, and the periodic sequences in Lemma 1 can be inverted independently.

We obtain
\[
 A_0\le\prod_i A_i^{b_i},
 \qquad
 B_0\le\prod_i B_i^{b_i}.
 \tag{42}
\]
Proposition 3 and weighted AM–GM give
\[
 \begin{aligned}
 1=A_0+B_0
 &\le\prod_i A_i^{b_i}+\prod_i B_i^{b_i}\\
 &\le\sum_i b_i(A_i+B_i)\le1.
 \end{aligned}
 \tag{43}
\]
All inequalities are equalities.

Thus every crossing quadruple in every representation is principal, with the same base cross ratio as its endpoints in \(X\):
\[
 A_i=A_0,\qquad B_i=B_0.
 \tag{44}
\]

In particular there exists a projective map sending the four principal flags of the base endpoints to the four actual flags.

For three distinct flags of a positive curve the projective map with their specified images is unique, if it exists. In adapted coordinates a transformation fixing two opposite flags is diagonal. Fixing the third flag's first line, with every coordinate nonzero, makes this diagonal scalar.

### 9.2. Positive entropy supplies crossings and branching

Let \(\mathscr L\) be the support upstairs of the lifted geodesic measure, temporarily forgetting orientation.

It contains crossing pairs. Here is an elementary proof avoiding any entropy theorem for laminations.

Restrict to a positive-measure box whose past endpoints and future endpoints belong to two disjoint small boundary arcs. Both arcs carry nonatomic endpoint distributions, and typical future fibers have nonatomic past distributions.

If no two pairs in the box crossed, the possible past endpoints on two ordered distinct future fibers would be ordered monotonically in the opposite direction. The interiors of the intervals spanned by the past fibers would be pairwise disjoint. At most countably many fibers could then contain more than one point. This contradicts the nonatomic conditional distributions over a nonatomic set of future endpoints.

A crossing is an open condition. Hence there is a nonempty open crossing relation on \(\mathscr L\).

We will use the following dense collection of typical lifted geodesics. For such a geodesic \(g=(p,f)\), there are infinitely many distinct \(p_n\to p\) with
\[
 (p_n,f)\in\mathscr L.
 \tag{45}
\]
This follows by conditional nonatomicity and the fact that almost every conditional sample is in the support of its conditional law. The analogous assertion with the other endpoint varying also holds.

The collection can be taken dense and invariant under all deck transformations.

### 9.3. Propagating the common projectivity

Make a graph on \(\mathscr L\) by joining two geodesics whenever they cross transversely.

Fix a typical \(g=(p,f)\) with property (45), and another geodesic \(h\) crossing it.

The four-flag equality gives a unique projectivity \(M(g,h)\) from the principal model into the given representation on this quadruple.

For all large \(n\), \((p_n,f)\) crosses \(h\) as well. Its projectivity with \(h\) agrees with \(M(g,h)\) on the three distinct flags given by \(f\) and the endpoints of \(h\). By uniqueness, it is the same projectivity.

Thus \(M(g,h)\) agrees with the boundary map on all these additional \(p_n\).

If \(h'\) is another crossing partner of \(g\), the identical argument shows that \(M(g,h')\) agrees on the same infinite set of \(p_n\). In particular the two projectivities agree on three distinct complete flags. They are equal.

Consequently all crossing partners of a typical \(g\) determine a single projectivity \(M_g\).

For any crossing pair of typical geodesics,
\[
 M_g=M_h.
\]
The crossing graph and continuity now give a single projectivity on each nontrivial component. More explicitly, approximate the vertices of any finite crossing chain simultaneously by typical vertices. All edges persist under this approximation. One can hold a typical crossing endpoint fixed to identify the resulting projectivities, then take limits at arbitrary vertices.

Thus on a component \(\mathscr C\) containing a crossing, for each \(i\) there exists \(M_i\) with
\[
 \xi_i(q)=M_i\,\xi^{\mathrm{prin}}_{X,d_i}(q)
 \qquad
 \text{for every endpoint }q\text{ of }\mathscr C.
 \tag{46}
\]

Let \(\Lambda=\operatorname{Stab}_\Gamma(\mathscr C)\). Equivariance and uniqueness give, for every \(\gamma\in\Lambda\),
\[
 \rho_i(\gamma)
 =
 M_i\,\iota_{d_i}(\rho_X(\gamma))\,M_i^{-1},
 \tag{47}
\]
where \(\iota_d\) is the principal representation.

It remains to demonstrate that the component has the subsurface interpretation claimed in the theorem.

### 9.4. Crossing components and convex cores

The union of the geodesics of a crossing component \(\mathscr C\) is connected. Write \(E_{\mathscr C}\) for the closure of its ideal endpoints and let
\[
 K_{\mathscr C}=\operatorname{Hull}(E_{\mathscr C})
 \subset\mathbb H^2.
\]

The interiors of the hulls of distinct nontrivial crossing components are disjoint.

Indeed, a geodesic of another component crosses none of \(\mathscr C\). The connected union of \(\mathscr C\) lies in one open half-plane determined by that geodesic. Therefore the opposite open ideal arc contains no points of \(E_{\mathscr C}\). Its endpoints lie in the closure of one complementary interval of \(E_{\mathscr C}\).

A chain of crossing geodesics outside \(\mathscr C\) must stay in the same such gap, since geodesics lying in distinct closed gaps cannot cross transversely. Hence the other component's entire hull lies outside the interior of \(K_{\mathscr C}\).

Also every geodesic in \(\mathscr C\) crosses another member and is in the interior of \(K_{\mathscr C}\), by the convex hull of the four endpoints.

It follows that
\[
 \Lambda\backslash\operatorname{int}K_{\mathscr C}
 \longrightarrow X
\]
is an isometric embedding.

Each nontrivial crossing component is relatively open in \(\mathscr L\). Any geodesic sufficiently close to a given member still crosses a fixed crossing partner. Thus there are at most countably many such components. Their union is invariant and has positive measure by the crossing argument. Ergodicity implies that it has full measure and that a single \(\Gamma\)-orbit of these components carries the measure.

Choose a component in that orbit for which typical recurrent geodesics are dense.

For a typical recurrent lifted geodesic \(g\) in it, return in positive and negative time to a sufficiently small lifted neighborhood, using deck transformations to recenter.

Every sufficiently good return belongs to \(\Lambda\). The recentered geodesic is close to \(g\), hence crosses the same chosen partner of \(g\), so its component is \(\mathscr C\).

Forward and backward recurrence therefore give sequences in \(\Lambda\) tending to the two endpoints of \(g\). Taking closures yields
\[
 E_{\mathscr C}\subseteq\Lambda_\infty,
\]
where \(\Lambda_\infty\) is the limit set of \(\Lambda\).

The reverse inclusion follows from \(\Lambda\)-invariance and closedness of \(E_{\mathscr C}\). We have
\[
 K_{\mathscr C}=\operatorname{Hull}(\Lambda_\infty).
 \tag{48}
\]
In particular \(\Lambda\) is non-elementary.

The quotient convex core has finite area, since its interior embeds in \(X\). It is a compact hyperbolic surface with geodesic boundary.

For the last assertion, one can use the finite-area convex-core criterion for Fuchsian groups. An elementary verification is to double the complete convex core along its geodesic boundary. The double is complete and finite-area, so has finitely generated fundamental group. The core is a retract of the double, hence also has finitely generated fundamental group. The original surface group is cocompact and has no parabolics. A finitely generated Fuchsian subgroup without parabolics has compact convex core.

Distinct boundary translates cannot cross since the hull interiors are disjoint. Their possible coincidences give exactly the familiar paired boundary copies of a cut surface.

Equations (47)–(48) give the asserted subsurface and its common principal structures. Every periodic orbit in the subsurface has \(H=0\), hence so does every current it carries, by periodic approximation in its convex cocompact geodesic flow.

Conversely, the Bowen–Margulis measure of any non-elementary common compact core gives a positive-entropy contact. This finishes the proof of Theorem C. \(\square\)

### 9.5. Three hyperbolic metrics

Theorem B follows immediately, with one sign issue to check.

By Theorem A, a positive-entropy contact requires
\[
 h_1+h_2+h_3=0.
\]

Two active coefficients would imply domination between distinct hyperbolic lengths with constant one, which is impossible by Thurston rigidity or (37).

If there is only one positive coefficient, normalization gives
\[
 \ell_1\ge t\ell_2+(1-t)\ell_3,\qquad 0<t<1.
\]
Equation (37) again contradicts distinctness.

Hence, after relabeling and rescaling,
\[
 H=t\ell_1+(1-t)\ell_2-\ell_3,\qquad 0<t<1.
 \tag{49}
\]
Theorem C with \(d_1=d_2=2\) applies.

In elementary hyperbolic language, at each crossing let
\[
 s_i=\cos^2(\theta_i/2).
\]
The two exchange inequalities read
\[
 \begin{aligned}
 s_3&\le s_1^t s_2^{1-t},\\
 1-s_3&\le(1-s_1)^t(1-s_2)^{1-t}.
 \end{aligned}
\]
Adding and using weighted AM–GM forces \(s_1=s_2=s_3\). This is the angle rigidity which starts the subsurface argument.

This extends the azimuthal simpleness mechanism of Danciger–Guéritaud–Kassel to its zero-diagonal limiting case, with a different conclusion there. Crossings are allowed in the limiting case, but they force a common isometric subsurface when the measure has positive entropy.

---

## 10. A nontrivial example in Hitchin \(\mathrm{SL}_3\)

Positive-entropy contact really occurs for higher-rank length comparisons. The following example also demonstrates why the diagonal restriction is sharp.

Let \(X\) be hyperbolic and \(c\) a separating simple closed geodesic. Write
\[
 \Gamma=\Gamma_A*_{\langle c\rangle}\Gamma_B.
\]
Let
\[
 \rho_0=\operatorname{Sym}^2\rho_X
\]
be the principal \(\mathrm{SL}_3\) representation.

In a basis diagonalizing \(c\), set
\[
 E_t=\operatorname{diag}(e^{-t},e^{2t},e^{-t}).
\]
Define the bulged representation by keeping \(\rho_0\) unchanged on \(\Gamma_A\) and conjugating its restriction to \(\Gamma_B\) by \(E_t\).

This gives a continuous path of representations starting at a Hitchin representation, hence remains in the Hitchin component.

Write
\[
 \mathcal H_t(\gamma)=
 \log\frac{\lambda_1(\rho_t(\gamma))}
 {\lambda_3(\rho_t(\gamma))}.
\]

I claim
\[
 \mathcal H_t(\gamma)\ge\mathcal H_0(\gamma)=2\ell_X(\gamma),
 \tag{50}
\]
with strict inequality for every periodic curve crossing \(c\), when \(t\ne0\).

Here is a matrix proof.

Choose the endpoints of the lift of \(c\) to be \(0,\infty\), putting the two sides in the positive and negative half-lines.

For \(a\in\Gamma_A\setminus\langle c\rangle\), the images under \(a\) and \(a^{-1}\) of \(0,\infty\) are positive. Thus, up to common sign, \(a\) has entry signs
\[
 \begin{pmatrix}+&-\\+&-\end{pmatrix}.
\]
For \(b\in\Gamma_B\setminus\langle c\rangle\), the corresponding signs are
\[
 \begin{pmatrix}+&+\\-&-\end{pmatrix}.
\]
These follow directly from the fractional-linear formula and the positions of the translates of the separating axis.

Put \(J=\operatorname{diag}(1,-1)\) in dimension two. Then
\[
 A=\operatorname{Sym}^2(aJ),\qquad
 B=\operatorname{Sym}^2(Jb)
\]
have strictly positive entries in the usual symmetric-power basis. The inserted matrices cancel because \(\operatorname{Sym}^2J\) commutes with \(E_t\).

A cyclically reduced alternating word therefore has holonomy represented by a positive matrix
\[
 M_t=\prod_{j=1}^m A_jE_t B_jE_{-t}.
 \tag{51}
\]

For every \(n\), the trace \(\operatorname{tr}(M_t^n)\) is a finite sum of positive exponentials of linear functions of \(t\). Its logarithm is convex. Consequently
\[
 t\longmapsto\log\lambda_1(M_t)
 =
 \lim_{n\to\infty}\frac1n\log\operatorname{tr}(M_t^n)
\]
is convex.

The principal representation preserves the symmetric anti-diagonal form, which identifies the contragredient of \(\rho_t\) with \(\rho_{-t}\). Hence
\[
 \mathcal H_t(\gamma)
 =\log\lambda_1(M_t)+\log\lambda_1(M_{-t}).
\]
It is even and convex, proving (50).

For an alternating word it is also analytic, by simplicity of the Perron eigenvalue. It is unbounded, since the \(11\)-entry in (51) has a positive monomial of order \(e^{3mt}\) as \(t\to+\infty\), obtained by using the middle index at each \(E_t\) and the first index at each \(E_{-t}\). The other Perron eigenvalue term is bounded below by the determinant-one condition.

An even analytic convex nonconstant function has a strict minimum at zero. This proves strictness for crossing curves.

For a curve on either side the length is unchanged. The convex cocompact subgroup on either side provides positive-entropy measures.

Thus
\[
 \frac12\mathcal H_t-\ell_X\ge0
\]
is a genuine proper supporting functional with positive-entropy contacts. Theorem C says that its positive-entropy ergodic contacts must be supported in common Fuchsian subsurfaces. Here any such subsurface cannot contain a periodic curve crossing \(c\), by the strict inequality above.

This example contrasts with the zero-entropy result for a single \(\mathrm{SL}_3\) cone. It uses two scalar length functions and a supporting plane through the normalized diagonal.

---

## 11. How far beyond Hitchin does the argument go?

### 11.1. A more general sufficient hypothesis

The proof of Theorem A uses only the following representation-theoretic properties, in addition to the hyperbolic coding.

1. Full-flag Anosov domination.
2. Hölder boundary maps.
3. For every ordered triple of distinct boundary points, nonzero projection to every simple coordinate of the relative unipotent.

The last property supplies both the regular nilpotents (21) and the root-coordinate estimate (32).

Thus Theorem A holds for arbitrary tuples satisfying these assumptions, including ones for which no positivity convention has been specified.

There is also a complex version for representations into complex simple groups, under the corresponding full-flag and nonvanishing hypotheses.

To see this, include both a representation and its complex conjugate, splitting its real coefficients equally. Work with their joint tensor embedding over \(\mathbb C\). In the Plücker argument the moduli of weight components determine the real Cartan element \(D\); unitary diagonal phases do not affect the ratios of norms. The Lie algebra and root arguments take place in the complex algebraic stabilizer. The estimate (32) uses absolute values.

In the final derivative argument choose compatible complex root coordinates on conjugate factors and local logarithms. The combined expression on the actual flags is real. Its limiting linear combination vanishes, so its complex-linear extension vanishes on the joint complex span. Equation (34) then has the same contradiction by independent root directions.

After recombining the conjugate factors, (1) follows for their real logarithmic modulus lengths.

In particular, for a tuple of convex cocompact \(\mathrm{PSL}_2(\mathbb C)\) surface representations, the simple-coordinate condition is automatic. There is only one coordinate, and it is nonzero for a triple of distinct boundary points. This gives the same off-diagonal entropy obstruction for real translation lengths of quasi-Fuchsian representations.

The conclusion is consistent with the positive-entropy slope-one examples of Canary–Kim, Proposition 1.7.

### 11.2. Bare Borel-Anosovness is insufficient

Here is an explicit counterexample to removing the third condition in general.

Let
\[
 \sigma(\gamma)=
 \begin{pmatrix}
 \widetilde\rho_X(\gamma)&0\\
 0&1
 \end{pmatrix}\in\mathrm{SL}_3(\mathbb R),
\]
where \(\widetilde\rho_X\) is a lift of the Fuchsian representation.

This is Borel-Anosov. Its logarithmic eigenvalue spectrum is
\[
 \left(\frac{\ell_X}2,0,-\frac{\ell_X}2\right).
\]
In particular each of its simple-root lengths is \(\ell_X/2\).

Now take the bulged Hitchin representation \(\rho_t\) of §10 with \(t\ne0\). The functional
\[
 H=(\alpha_1+\alpha_2)(\rho_t)
      -2(\alpha_1+\alpha_2)(\sigma)
 \tag{52}
\]
is exactly
\[
 \mathcal H_t-2\ell_X.
\]
It is nonnegative and has genuine positive-entropy contacts on either subsurface side. But its simple-root coefficient sum is
\[
 1+1-2-2=-2.
\]

This violates (3).

The obstruction is visible in the flag geometry. The reducible representation \(\sigma\) has a constant middle direction, and its relative unipotents have vanishing simple entries. Its conditional algebraic structure need not have the root restriction property (22).

So the full-flag Anosov condition alone cannot imply the proposed coefficient-sum theorem. The active role of positivity or the weaker triple condition is essential.

## 12. A further subgroup consequence

There is a particularly useful strengthening of the conditional-span argument when one wants subgroup information without an angle inequality.

I record the rank-one algebraic version. It applies to arbitrarily many factors and mixed signs.

### Proposition 4 — Algebraic marked metrics

Suppose the Fuchsian holonomies of a finite tuple of marked hyperbolic metrics can all be conjugated to matrices with real algebraic entries.

For a positive-entropy ergodic contact, there is a non-elementary subgroup \(\Delta<\Gamma\) such that

* the holonomies of the metrics in each refined class of Theorem A are conjugate on \(\Delta\);
* almost every lifted geodesic of the measure has both endpoints in a translate of the limit set of \(\Delta\).

In particular \(H\) vanishes on every element of \(\Delta\).

Here the algebraicity hypothesis is used for a quantitative separation argument. It is unnecessary in Theorems A–C.

**Proof.**

In rank one, the semisimple Lie algebra of §5 projects onto every \(\mathfrak{sl}_2\) factor. A subdirect algebra of a product of simple Lie algebras is a product of diagonal graph algebras, by the Lie-algebra version of Goursat's lemma.

After measurably fixing representatives of the partition, we obtain projectivities \(M_{ij}(x)\) between factors in each class. They conjugate the corresponding graph factors. They are unique since the centralizer of the full projective \(\mathrm{PSL}_2\) action is trivial.

They satisfy the equivariance equation
\[
 M_{ij}(Tx)=
 \rho_j(g(x))M_{ij}(x)\rho_i(g(x))^{-1}.
 \tag{53}
\]
They are measurable functions of \(E\). In a fixed graph type the operation of taking the Lie algebra of the stabilizer and then its graph maps is locally smooth on constant-rank charts, by linear algebra and the projective adjoint action.

Let \(M\) denote their finite collection.

We need a slightly uniform form of the information estimate in Lemma 2. For arbitrary \(N,\epsilon>0\) there is a compact good set of measure arbitrarily close to one such that the possible \(M\)'s there have covering number at most \(e^{\epsilon n}\) at radius \(e^{-Nn}\), for all sufficiently large \(n\).

Here are details of this strengthening for the spans, which then passes to \(M\) on compact constant-rank charts. Choose a fixed number \(k\) of conditionally independent past samples giving a uniformly well-conditioned spanning matrix on a joint event of arbitrarily large probability. For length \(m=Kn\), the likelihood ratio of the conditional \(k\) past blocks to their unconditioned product law has logarithm \(o(n)\) almost surely, by the conditional and unconditioned Shannon–McMillan theorems. Egorov's theorem and disintegration give a large set of futures on which the good spanning event and the likelihood bound have conditional probability at least \(1/2\), simultaneously for all sufficiently large \(n\). The unconditional product law of samples recovering any one of those spans to radius \(e^{-Nn}\) is therefore at least \(\frac12e^{-\epsilon n/2}\), increasing \(K\) if needed. Disjoint balls and packing give the assertion.

Choose such a good set \(K\), further restricting it so that all the projectivities and their inverses lie in compact sets of matrix charts.

For the positive-entropy process one can also require that a future endpoint shadow corresponding to a displacement of \(n\) coding steps has \(\nu|_K\)-measure at most \(e^{-an}\) for some \(a>0\). Here is a standard way to obtain this estimate. By Brin–Katok local entropy and Egorov, work on a positive-measure compact lifted flow box with uniform exponentially small forward Bowen balls. A sufficiently small future arc of radius \(e^{-bn}\), with past and time in a fixed small box, stays in a forward Bowen ball for a positive multiple of \(n\) units of time, by hyperbolic coordinates. A length-\(n\) displacement determines just such a shadow, since the roof is bounded below. A finite subdivision of the past and time boxes gives the bound. Equivalently the estimate can be made on the suspension over \(K\) and divided by a fixed small time interval.

Take \(\epsilon<a/4\). Group points of
\[
 K\cap T^{-n}K
\]
according to the bins of \(M(x)\) and \(M(T^nx)\) at radius \(e^{-Nn}\). There are at most \(e^{2\epsilon n}\) groups.

The total measure of groups containing at most \(Cn\) distinct deck displacements is at most
\[
 O(n)e^{2\epsilon n-an}.
\]
This is summable. For almost every point, at all sufficiently large returns to \(K\), its group therefore contains more than \(Cn\) distinct displacements, for any fixed sufficiently large \(C\).

Choose the reference displacement and two others so that the corresponding relative loops \(A_n,B_n\) do not commute. This is possible because centralizers of nontrivial elements of a surface group are cyclic and any such cyclic subgroup has \(O(n)\) elements in a word ball of radius \(O(n)\), uniformly.

By (53), the two relative loops approximately fix the projectivities at the initial point. Quantitatively,
\[
 \|\rho_j(A_n)M_{ij}-M_{ij}\rho_i(A_n)\|,
 \quad
 \|\rho_j(B_n)M_{ij}-M_{ij}\rho_i(B_n)\|
 \le e^{-(N-C_0)n},
 \tag{54}
\]
after appropriate choice of matrix lifts and signs. The constant \(C_0\) accounts for the exponential norm bounds of the displacement matrices. One can instead make (54) in the adjoint representations to avoid signs.

All entries of the matrices in these equations belong to a fixed number field and have logarithmic heights \(O(n)\), since they are products of \(O(n)\) fixed algebraic generators and their inverses.

Consider the homogeneous linear system in the unknown intertwiner \(M_{ij}\). Every nonzero minor of its coefficient matrix is bounded below by \(e^{-C_1n}\) by the elementary number-field height bound. Thus a full-rank system cannot have a bounded, approximately invertible unit-normalized solution with error smaller than \(e^{-C_2 n}\).

Take \(N\) larger than these constants. The system has an exact nonzero solution within \(e^{-(N-C_3)n}\) of the approximate one, by the same minor bounds and elementary linear algebra. This solution is invertible.

The projective solution is unique because \(A_n,B_n\) generate a non-elementary Fuchsian subgroup, whose projective centralizer is trivial.

We have therefore found exact projectivities \(M^{(n)}\), with algebraic entries of logarithmic height \(O(n)\), satisfying
\[
 d(M(x),M^{(n)})\le e^{-(N-C_3)n}.
 \tag{55}
\]
The height bound for the exact solution depends on the fixed matrix dimensions and the generators, independently of \(N\).

Distinct such algebraic solutions at lengths \(n,m\) are separated in compact charts by at least \(e^{-C_4(n+m)}\), again by the height bound.

Almost every point of \(K\) has return times \(n_j\) with \(n_{j+1}/n_j\to1\), by the ergodic theorem. Taking \(N\) sufficiently large in (55) forces consecutive exact projectivities at those times to agree, eventually. Their limit is \(M(x)\).

Hence \(M\) is countably valued almost everywhere on \(K\). Equivariance and ergodicity imply it lies almost surely in one countable \(\Gamma\)-orbit.

Choose an atom \(M_*\) of positive measure and take its stabilizer \(\Delta\) for (53). Positive and negative returns to this atom give displacement sequences in \(\Delta\) approaching the future and past endpoints. Their distributions are nonatomic, so \(\Delta\) is non-elementary.

The stabilizer equations give the claimed conjugacies. The coefficient sums vanish in every class, so \(H\) vanishes on \(\Delta\). \(\square\)

This proposition is less geometric than Theorem B. It gives a common subgroup, without implying that its core embeds in the surface. I have not removed the algebraicity hypothesis from this particular argument for arbitrary mixed-sign tuples.

---

## 13. What remains open in this approach

There are three distinctions worth retaining.

**First, an average-length identity is not a global spectral identity.** The semisimple stabilizer in Theorem A is associated with the conditional configuration of the measure. It can be much smaller than the Zariski closure of the original representation. The bulging example illustrates exactly this phenomenon.

**Second, the diagonal condition is necessary, not sufficient.** Even if the coefficient sum vanishes, the contact might consist only of zero-entropy measures. For hyperbolic triples, Theorem B identifies the additional geometric condition which is needed.

**Third, the common subsurface proof uses a sign condition and a distinguished base length.** Its essential inequalities are (42)–(43). With several negative coefficients these inequalities no longer force equality in each term. For a general comparison of two non-Fuchsian Hitchin Hilbert lengths there is no Fuchsian equality \(A_0+B_0=1\) on the negative side. I do not claim the corresponding classification in that generality.

The main conclusion for Danciger's question is therefore the following.

> For Hitchin tuples, the positive-entropy part of the boundary is confined to supporting planes through the principal diagonal, with the substantially stronger restriction that the coefficients cancel separately at every distinct Lyapunov simple-root average. For a single Hitchin \(\mathrm{SL}_3\) representation the proper boundary has zero entropy. For three marked hyperbolic metrics, positive-entropy ergodic boundary contacts are precisely the common-isometric-subsurface phenomenon. The analogous rigidity holds for positive combinations of normalized Weyl-vector lengths against a Fuchsian length.

The mechanism consists of the rank-one pairing exchange, exact two-sided measurability of the conditional algebraic span, and the resulting restriction of simple roots to a common semisimple Cartan. Flag positivity is what makes that mechanism genuinely higher rank.