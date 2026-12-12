# How complicated can an optimal switching strategy be?

> **Unreviewed working paper.** This is an AI-generated mathematical proposal. The conclusions below are the draft’s claims. They have not been independently established. See the [research index](README.md) for scope and open questions.

Suppose you have several different operations you can perform on a two-dimensional system. At each time step you choose one operation. You want the system to grow as fast as possible in the long run.

**How much randomness, memory, and combinatorial complexity can an optimal strategy require?**

The connection to hyperbolic surfaces is the geometry of products of $2\times2$ matrices. But the problem makes sense without any knowledge of hyperbolic surfaces.

The proposed argument goes from generic exponential separation of certain matrix products to **linear symbolic complexity**, which is considerably stronger than zero entropy.

The proof also suggests a general explanation for the appearance of devil's staircases in optimal switching problems.

Novelty remains open.

---

# 1. The problem

Let
$$
A_1,\ldots,A_k\in\mathrm{GL}_2^+(\mathbb R)
$$
be invertible real matrices of positive determinant.

At step $n$, choose a symbol $i_n\in\{1,\ldots,k\}$, and evolve the system by
$$
v_{n+1}=A_{i_n}v_n.
$$

The maximum possible exponential growth rate is given by the **joint spectral radius**
$$
\widehat\rho(A)=
\lim_{n\to\infty}
\max_{i_1,\ldots,i_n}
\|A_{i_n}\cdots A_{i_1}\|^{1/n}.
$$

The limit exists by submultiplicativity, independently of the norm.

Let
$$
\Sigma=\{1,\ldots,k\}^{\mathbb Z}
$$
and let $T$ be its left shift. For an invariant probability $\mu$, define the top Lyapunov exponent
$$
\lambda_A(\mu)
=
\lim_{n\to\infty}
\frac1n\int\log\|A_{x_{n-1}}\cdots A_{x_0}\|\,d\mu(x).
$$

The subadditive variational principle says
$$
\log\widehat\rho(A)=\max_\mu\lambda_A(\mu).
$$

A measure attaining this maximum is called a maximizing measure.

The closed union of their supports is called the maximizing Mather set. Denote it by $K_A$.

For any compact shift-invariant set $K$, let
$$
p_K(n)=
\#\{\text{distinct length-}n\text{ words occurring in }K\}.
$$

Here are some reference points.

| Type of switching strategy | Typical word complexity |
|---|---:|
| A fixed periodic strategy | Bounded |
| A Sturmian strategy | $n+1$ |
| Coding of a finite interval exchange | $O(n)$ |
| Some more complicated deterministic systems | Polynomial or intermediate |
| A genuinely random binary strategy | $2^n$ |

Its topological entropy is
$$
h_{\rm top}(K)=\lim_{n\to\infty}\frac{\log p_K(n)}n.
$$

The classical finiteness conjecture asked whether a periodic strategy always achieves the joint spectral radius. That conjecture is false.

A more forgiving and, I think, more revealing question is whether optimal strategies generically have low complexity.

---

# 2. The proposed theorem

It is convenient to separate the expansion of the determinant from the projective action.

Write
$$
A_j=e^{t_j}B_j,\qquad B_j\in\mathrm{SL}_2(\mathbb R).
$$
Then
$$
\lambda_A(\mu)=\lambda_B(\mu)+\sum_j t_j\mu([j]).
$$

Thus the scalar $t_j$ is a reward for using operation $j$.

Let $R_\theta$ denote the planar rotation by angle $\theta$.

## Theorem 1. Generic linear complexity of optimal switching

Fix $B_1,\ldots,B_k\in\mathrm{SL}_2(\mathbb R)$.

Identify the projective action of each $B_j$, after a Cayley transformation, with a Möbius automorphism $F_j$ of the complex unit disk.

Suppose that the points
$$
F_1(0),\ldots,F_k(0)
$$
are pairwise distinct, and that the points
$$
F_1^{-1}(0),\ldots,F_k^{-1}(0)
$$
are pairwise distinct.

These are generic conditions.

Then there is a set of angles $E$ of Hausdorff dimension zero such that, for every $\theta\notin E$, the following assertions hold.

### A. Linear complexity

For every choice of real rewards $t_1,\ldots,t_k$, the maximizing Mather set for
$$
A_j=e^{t_j}R_\theta B_j
$$
satisfies
$$
\boxed{p_{K_A}(n)\le C_A(n+1).}
\tag{1}
$$

The constant may depend on the tuple and the rewards.

### B. Structure of optimal measures

Every ergodic maximizing measure is either periodic or measurably isomorphic to a finite interval exchange, with the symbols obtained from a finite interval partition.

In particular,
$$
\boxed{h_\mu(T)=0}
\tag{2}
$$
for every maximizing measure.

### C. Prescribed frequencies

Instead of assigning rewards, prescribe the proportions of use
$$
\mu([j])=q_j,\qquad q_j\ge0,\quad\sum_jq_j=1.
$$

The union of the supports of measures maximizing $\lambda_{R_\theta B}$ subject to these constraints also has linear word complexity.

### D. Finite-memory objectives

The same linear-complexity conclusion holds when the permissible sequences form a subshift of finite type and the objective is
$$
\lambda_{R_\theta B}(\mu)+\int \varphi\,d\mu,
\tag{3}
$$
where $\varphi$ is an arbitrary locally constant function.

In particular, the exceptional angles can be chosen independently of the rewards and the finite-memory constraints.

There is a corresponding generic consequence for the matrices themselves.

## Corollary 2

For Lebesgue-almost every finite tuple of orientation-preserving real $2\times2$ matrices, conclusions A–D hold.

The assertion remains true after arbitrary positive rescaling of the individual matrices.

This follows from Theorem 1 by Fubini and invariance of the smooth measure class under simultaneous rotations.

## Theorem 3. Rational frequency locking

Fix a tuple satisfying Theorem 1, and define
$$
P(t_1,\ldots,t_k)
=
\log\widehat\rho(e^{t_1}A_1,\ldots,e^{t_k}A_k).
$$

There is a countable union of open convex regions whose union has full Lebesgue measure in $\mathbb R^k$, on each of which
$$
\boxed{P(t)=b+\sum_j q_jt_j}
\tag{4}
$$
for a fixed rational probability vector $q$.

Every maximizing invariant probability on such a region has frequency vector $q$.

The exceptional set can be bounded in Hausdorff dimension by $k-1$.

For two matrices, after removing the irrelevant common scalar, the one-dimensional response function
$$
t\longmapsto\log\widehat\rho(A_1,e^t A_2)
$$
is locally affine with rational slope outside a set of Hausdorff dimension zero.

This last result describes a devil's-staircase phenomenon in some generality.

Importantly, these assertions do **not** settle the almost-everywhere finiteness conjecture. Rational symbol frequencies alone do not imply periodicity. I return to this distinction at the end.

---

# 3. What is already known

The closest previous paper I found is:

* Jairo Bochi and Michał Rams, [*The entropy of Lyapunov-optimizing measures of some matrix cocycles*](https://arxiv.org/abs/1312.6718).

Their Theorem 2 proves zero entropy under domination and a two-sided nonoverlap condition.

Their Appendix A.5 explicitly raises several questions relevant here:

* Can the nonoverlap condition be replaced with a weaker typical condition?
* Can zero entropy be strengthened to linear or polynomial complexity?
* What happens when frequencies of the matrices are prescribed?
* What is the connection with hyperbolic surfaces?
* Can one establish zero entropy for maximizing measures without domination of the entire cocycle?

These are unusually close to the questions that arise from the preceding multi-length problem.

Further relevant papers are:

* Boris Solomyak and Yuki Takahashi, [*Diophantine property of matrices and attractors of projective iterated function systems in $\mathbb{RP}^1$*](https://arxiv.org/abs/1902.11059). Their Theorem 1.2 establishes strong Diophantine separation for almost every tuple strictly preserving a simplicial cone.
* Reza Mohammadpour, [*Entropy of Lyapunov maximizing measures of $\mathrm{SL}(2,\mathbb R)$ typical cocycles*](https://arxiv.org/abs/2109.00469). The main zero-entropy theorem assumes injectivity of the two invariant-direction maps on the Mather set.
* Rui Gao, [*Lyapunov maximizing measures for balanced pairs of matrices*](https://arxiv.org/abs/2512.07340). This proves unique Sturmian maximization for a particular class of pairs.
* Ian Morris, [*Mather sets for sequences of matrices and applications to the study of joint spectral radii*](https://arxiv.org/abs/1109.4615), for the general structure of maximizing sets.

The main conceptual difference in the approach below is the order of the proof.

One first gets a weak complexity bound from analytic separation of matrix products. That bound is then used to prove injectivity of the direction maps **on the optimizing language itself**. Finally, injectivity and order on the projective line give linear complexity.

There is no need to assume that the original matrices have disjoint projective images.

---

# 4. Four ingredients

Here is the overall mechanism.

1. The projective actions of planar matrices admit a useful complex deformation. This establishes generic separation of a particular determinant expression, even for languages on which domination holds only locally.
2. Convexity of an extremal norm forces the optimizing past and future directions into an ordered relation.
3. Information theory shows that such an ordered relation prevents an exponential number of optimizing words when those words obey the determinant separation.
4. Once the optimizing language has zero entropy, complex analytic transversality excludes even a single collision of distinct past or future directions, outside an exceptional parameter set of dimension zero.

The fourth step is a useful bootstrap. It moves from a weak entropy conclusion to an exact geometric rigidity statement.

I will establish these ingredients individually.

---

# 5. Analytic separation on a dominated language

For a word $w=w_1\cdots w_n$, use chronological matrix multiplication
$$
A_w=A_{w_n}\cdots A_{w_1}.
$$

A compact subshift $Y\subset\Sigma$ will be called dominated for an $\mathrm{SL}_2$-tuple if there are continuous invariant real lines $u(x),s(x)$, uniformly separated from one another, for which
$$
\frac{\|A_{x_{n-1}}\cdots A_{x_0}|_{s(x)}\|}
{\|A_{x_{n-1}}\cdots A_{x_0}|_{u(x)}\|}
\le C e^{-cn}.
\tag{5}
$$

The line $u(x)$ is determined by the infinite past, and $s(x)$ by the infinite future. Their dependence on the corresponding half-sequence is exponential.

We use standard elementary facts about dominated splittings. In dimension two they also follow directly by iterating contracting projective cones.

In particular, domination on $Y$ persists in a neighborhood of the matrix parameter and on some sufficiently accurate outer finite-type approximation to $Y$.

For clarity, the last assertion does not require $Y$ itself to be of finite type. Choose a sufficiently large block length $N$ for which the invariant cones contract strictly under $N$-step products. Approximate their centers by functions of finite coordinate windows and enlarge the cones slightly. All the strict cone inclusions are then finite-window conditions. Retaining the allowed windows gives an outer finite-type approximation with the same strict inclusions.

The reverse direction gives the complementary cones.

## Lemma 5.1. Determinant separation

Under the nondegeneracy assumptions in Theorem 1, outside a set of angles of Hausdorff dimension zero, the following holds simultaneously on every compact dominated subshift $Y$.

There is $C>0$ such that for any two admitted words $w,v$ of equal length $n\ge2$ which differ at both their first and their last symbol,
$$
\boxed{
|\det(A_w-A_v)|,\quad |\det(A_w+A_v)|
\ge e^{-Cn}.
}
\tag{6}
$$

Here the $A_j$ denote the determinant-one rotated matrices.

In particular, after stripping common prefixes and suffixes, the same conclusion holds for distinct equal-length words having equal symbol counts.

### Proof

In disk coordinates write
$$
F_j(w)=\frac{a_jw+b_j}{c_jw+d_j}.
$$
Choose determinant-one disk-preserving representatives.

A simultaneous real rotation corresponds projectively to multiplying the output coordinate by $z$, with $|z|=1$. The harmless choice between angle $\theta$ and angle $2\theta$ will be suppressed.

Represent the deformation by
$$
G_j(z)=
\begin{pmatrix}z&0\\0&1\end{pmatrix}
\begin{pmatrix}a_j&b_j\\c_j&d_j\end{pmatrix}.
$$

For $|z|<1$, these maps send the disk strictly into itself.

For a word $w$, write
$$
G_w(z)=
\begin{pmatrix}
a_w(z)&b_w(z)\\
c_w(z)&d_w(z)
\end{pmatrix}.
$$

The entry $d_w(z)$ does not vanish in the open unit disk. Indeed the product is a composition of disk maps defined at zero.

Normalize by the bottom right entry, and write
$$
\frac{G_w(z)}{d_w(z)}
=
\begin{pmatrix}
p_w(z)q_w(z)+\epsilon_w(z)&p_w(z)\\
q_w(z)&1
\end{pmatrix},
\tag{7}
$$
where
$$
p_w=\frac{b_w}{d_w},\qquad
q_w=\frac{c_w}{d_w},\qquad
\epsilon_w=\frac{z^n}{d_w^2}.
$$

The function $p_w$ is the projective image of the disk center.

On the unit circle, $q_w$ is, up to sign and conjugation, the inverse projective image of the center.

The key normalized expression is
$$
D_{w,v}^{\pm}(z)
=
\frac{\det(G_w(z)\pm G_v(z))}{d_w(z)d_v(z)}.
$$

Expanding the determinant gives
$$
D_{w,v}^{\pm}(z)
=
\frac{2z^n}{d_wd_v}
\ \pm\
\big((p_w-p_v)(q_w-q_v)+\epsilon_w+\epsilon_v\big).
\tag{8}
$$

### Analytic compactness on dominated arcs

Fix an outer finite-type language $Y$ and a closed arc of angles on which it is dominated, with domination persisting in a slightly larger arc.

The functions in (7) extend holomorphically to a fixed complex neighborhood of the smaller arc, with uniform bounds. The $\epsilon_w$ tend to zero exponentially uniformly on a smaller neighborhood.

Here is the graph-transform justification.

At a real parameter, sufficiently long blocks send fixed small complex projective neighborhoods of the unstable directions strictly inside the next such neighborhoods, with contraction factor below $1/2$. The disk center is uniformly transverse to every real stable direction. After a sufficiently long fixed initial block, it lies in the contracting neighborhoods.

These are strict inclusions on compact sets, so they persist for nearby complex parameters. Grouping products into those fixed-length blocks gives uniform contraction and holomorphic dependence.

In particular, the projective images of the center stay in finite charts, the denominators $d_w$ are nonzero, and the derivative of the projective product at zero decays exponentially.

That derivative is $\epsilon_w$.

The same argument applied to inverse products, or to their reflected holomorphic expressions, supplies the uniform bounds for $q_w$.

This also explains why mere nonuniform positivity of an individual exponent would not immediately suffice for this part of the proof.

### Nonvanishing of the limiting analytic functions

First suppose $n\to\infty$ along a sequence of pairs $w,v$ with different first and last symbols.

By passing to subsequences, the output pasts converge and the input futures converge. Formula (8) then converges locally holomorphically to
$$
\pm(p-p')(q-q').
\tag{9}
$$

I claim neither factor is identically zero.

For the first factor, continue the projective compositions into the open unit disk in parameter $z$. On compact subsets of $|z|<1$, the maps $zF_j$ are uniformly contracting in the hyperbolic disk metric.

The infinite compositions therefore define holomorphic functions there.

Their values agree with the continuations obtained by the dominated graph transform near the real arc. This follows by taking the same finite compositions in the overlapping domain.

Near $z=0$, the output function satisfies
$$
p(z)=zF_{w_n}(0)+O(z^2),
$$
where the terminal symbol refers to the fixed first symbol of the reversed infinite past.

The two terminal symbols differ, and their center images are distinct. Thus $p-p'$ cannot vanish identically.

For the other factor use the inverse tuple. The family
$$
(R_\theta B_j)^{-1}=B_j^{-1}R_{-\theta}
$$
is simultaneously conjugate to the family $R_{-\theta}B_j^{-1}$. The distinctness of inverse center images gives the same nonidentity for $q-q'$.

Consequently (9) is a nonzero analytic germ.

For bounded word lengths one can also check nonidentity directly.

For $n\ge2$,
$$
p_w(z)=zF_{w_n}(0)+O(z^2),\qquad
q_w(z)=\frac{c_{w_1}}{d_{w_1}}+O(z).
$$
The terms involving $z^n$ in (8) are $O(z^2)$.

The coefficient of $z$ in (8) is therefore
$$
\pm
\big(F_{w_n}(0)-F_{v_n}(0)\big)
\left(
\frac{c_{w_1}}{d_{w_1}}-
\frac{c_{v_1}}{d_{v_1}}
\right),
$$
which is nonzero.

The restriction $n\ge2$ matters. For words of length one a parabolic relative matrix can make a determinant identically zero. The equal-count application below avoids this exception.

### Quantitative analytic transversality

We use a basic fact about a compact family of holomorphic functions on a common neighborhood of a real interval, none of whose limiting functions vanishes identically.

There are constants $M,C_0,r$ such that every member $f$ of the family has
$$
\{t:|f(t)|<\delta\}
$$
covered by at most $M$ intervals of length $C_0\delta^{1/r}$.

To prove it, compactness and analyticity give a finite collection of neighborhoods in function-parameter space on each of which some real or imaginary derivative of order at most $r$ is bounded away from zero. On the corresponding real intervals, the assertion follows from the divided-difference theorem. A scalar function with its $j$-th derivative bounded away from zero cannot be smaller than $\delta$ at $j+1$ points separated by a sufficiently large multiple of $\delta^{1/j}$.

Apply this to (8). There are at most $k^{2n}$ pairs at length $n$.

For each $L>0$, the set of parameters at which
$$
|D_{w,v}^{\pm}|<e^{-Ln}
$$
for some admissible pair infinitely often has Hausdorff dimension at most
$$
\frac{2r\log k}{L}.
$$

Intersect these exceptional sets as $L\to\infty$, adding the countably many exact zeros of finite-word expressions.

This gives a set of Hausdorff dimension zero outside which there is an exponential lower bound.

On the unit circle the disk matrices corresponding to real determinant-one matrices satisfy $|d_w|\ge1$. The normalized lower bound thus implies the desired lower bound for the unnormalized determinant, since the common scalar passing between the disk representatives and the real determinant-one products has modulus one.

There are countably many finite-type languages and countably many compact parameter arcs needed to cover their dominated regions. The countable union of the resulting dimension-zero exceptions still has dimension zero.

Finally, common prefixes and suffixes can be factored out of $A_w\pm A_v$ without changing the determinant in the determinant-one normalization.

If the words have equal symbol counts, the nonempty remaining pair cannot have length one.

This proves the lemma. $\square$

---

# 6. The geometry of a maximizing trajectory

I first treat the full shift and a reward vector $t$ for which
$$
\beta=\log\widehat\rho(e^{t_j}A_j)>\max_j t_j,
\tag{10}
$$
where $A_j\in\mathrm{SL}_2(\mathbb R)$.

This is the cleanest case.

Normalize
$$
B_j=e^{t_j-\beta}A_j.
$$

The normalized joint spectral radius is $1$, and
$$
\det B_j\le\delta<1.
\tag{11}
$$

For an irreducible tuple there is an extremal norm $\|\cdot\|_*$ such that
$$
\|B_jv\|_*\le\|v\|_*
\quad\text{for every }j,v.
\tag{12}
$$

We will only need existence, not uniqueness or differentiability.

For completeness, it can be obtained from boundedness of the normalized semigroup. Irreducibility implies that for any two unit vectors $x,y$, some member of the finite set consisting of the identity and the individual generators satisfies
$$
|\langle y,Bx\rangle|\ge c>0
$$
uniformly over $x,y$. Otherwise compactness would give a common invariant line. A product of sufficiently large norm could then be concatenated repeatedly with these short connectors and yield joint spectral radius greater than one. Thus the normalized products are bounded, and the supremum of their actions on the Euclidean norm defines (12).

Let $K$ be the maximizing Mather set.

For every word $w$ in its language,
$$
\|B_w\|_*=1.
\tag{13}
$$

Indeed $\log\|B_w\|_*\le0$. For every maximizing invariant probability its integral over the length-$|w|$ cylinders must vanish, by the subadditive formula for the exponent. Therefore the norm is one on every block in the support. Pass to the closed union.

By (11) and (13), every admitted normalized product has its largest singular value bounded above and below by positive constants and its second singular value exponentially small.

Consequently the restriction to $K$ is dominated.

Let $u(x)$ be the expanding projective direction, and $s(x)$ the contracting one. Choose a vector $X(x)$ on $u(x)$ with
$$
\|X(x)\|_*=1.
$$

There is a corresponding norm-one supporting covector $\ell(x)$, with kernel $s(x)$, satisfying
$$
\ell(x)X(x)=1.
\tag{14}
$$
The representatives are determined up to simultaneous sign.

They obey
$$
B_{x_0}X(x)=\pm X(Tx),
\qquad
B_{x_0}^{\mathsf T}\ell(Tx)=\pm\ell(x).
\tag{15}
$$

These statements can be seen by taking successively longer past products of norm one. They converge projectively to rank-one operators. A vector attaining the norm of a longer product attains the norm of each intervening block, because each factor is nonexpanding. The forward limiting line therefore consists of vectors on which the norm is preserved. Applying the same argument to the transposed future products gives the supporting covector and (14).

In particular,
$$
|\ell(x)X(y)|\le1
\qquad(x,y\in K).
$$
Combining the two orders gives
$$
|\ell(x)X(y)\ell(y)X(x)|\le1.
\tag{16}
$$

Using homogeneous coordinates for $u,s$, this is the cross-ratio inequality
$$
\left|
\frac{[u(y),s(x)][u(x),s(y)]}
{[u(x),s(x)][u(y),s(y)]}
\right|\le1.
\tag{17}
$$

This is the precise relationship with the original geometric problem. A convex supporting condition on a set of possible growth rates becomes a projective ordering condition on pairs of past and future directions.

## Lemma 6.1. Ordered relation

The set
$$
\mathcal R=\{(u(x),s(x)):x\in K\}
$$
can be partitioned into finitely many pieces on each of which it is an ordered monotone correspondence between two intervals.

### Proof

The lines $u(x)$ and $s(x)$ are uniformly separated.

Cut the first projective circle into sufficiently small arcs. On each such arc, the corresponding second coordinates lie in a complementary arc separated by a fixed gap.

Choose an affine coordinate in which both arcs are finite and disjoint.

In that chart the cross ratio in (17) has positive sign, and its difference from $1$ is proportional, with a fixed nonzero sign, to
$$
(u(x)-u(y))(s(x)-s(y)).
$$

The inequality therefore gives a fixed relative order for the two coordinates.

There are finitely many arcs. $\square$

There can be vertical and horizontal segments in this relation. It need not be the graph of a function at this stage.

This is why the next ingredient is needed.

---

# 7. A finite information argument for subexponential complexity

This section establishes zero entropy without any injectivity hypothesis on the projective maps.

In fact it yields a stretched exponential bound as an intermediate result.

## Lemma 7.1. Endpoint rigidity of a word

Assume the determinant separation of Lemma 5.1.

There exists $C_1>0$ such that any two length-$n$ words in the maximizing language, with equal symbol counts, are identical if they have realizations for which

* their initial expanding lines are within $e^{-C_1n}$;
* their terminal expanding lines are within $e^{-C_1n}$.

The same assertion holds using the initial and terminal contracting lines.

### Proof

Suppose the two words are $w,v$.

By the Lipschitz equivalence between Euclidean norm and the extremal norm, unit extremal vectors on nearby lines can be chosen with Euclidean difference bounded by a constant times the distance of the lines.

By (15), the two normalized products take the chosen initial unit vectors to their terminal unit vectors, up to sign.

The products have uniformly bounded norm.

Consequently, for some sign,
$$
\|(B_w\pm B_v)X\|
\le C e^{-C_1n}
$$
for a Euclidean vector $X$ bounded away from zero.

The operator norm of $B_w\pm B_v$ is bounded. Hence
$$
|\det(B_w\pm B_v)|\le C'e^{-C_1n}.
$$

The common letter counts give a common scalar relating $B_w,B_v$ to $A_w,A_v$. It costs at most an exponential factor $e^{O(n)}$ when passing back to determinant-one products.

For sufficiently large $C_1$, this contradicts (6) unless $w=v$.

Use (15) for the transposed products and their supporting covectors to obtain the contracting-line version. $\square$

The number of possible letter-count vectors at length $n$ is polynomial:
$$
\#\{(n_1,\ldots,n_k):\textstyle\sum n_i=n\}
\le(n+1)^k.
\tag{18}
$$

Thus the initial and terminal expanding lines specified to sufficient exponential precision determine the word up to polynomial ambiguity. The contracting lines enjoy the same property.

## Lemma 7.2. A label visible in either direction

Quantize the two endpoint circles into intervals of diameter at most $e^{-C_1n}$, in the finitely many ordered charts of Lemma 6.1.

Write $U,S$ for the two respective quantized coordinates.

There is a random label $Z$ which consists of a choice of one of the coordinates and its quantized value, satisfying
$$
H(Z\mid U)=O(1),\qquad H(Z\mid S)=O(1).
\tag{19}
$$

The bound is independent of $n$ and of the probability distribution on the ordered relation.

### Proof

Consider one ordered chart and form the bipartite graph of occupied grid cells. One vertex class consists of the possible $U$-intervals, the other of the $S$-intervals. An edge means that the corresponding grid cell meets the relation.

Monotonicity implies that the graph is a forest.

Indeed, if a cycle existed, take the first row appearing in the cycle. This row is incident to two distinct columns of the cycle. A later row must be incident to the earlier of those columns, contradicting the order constraint.

Root each tree arbitrarily.

For each occupied cell choose as label its parent vertex, together with the coordinate type and chart number.

Given either endpoint vertex, the label can be recovered with a bounded amount of additional information. If the vertex is the chosen parent, simply use it. Otherwise use its unique parent.

This proves (19), with a bounded chart flag. $\square$

The label need not always be the expanding direction. That is the point of the construction.

## Lemma 7.3. Stretched exponential complexity

For some $\alpha<1$,
$$
\boxed{p_K(n)\le\exp(O(n^\alpha)).}
\tag{20}
$$

### Proof

Put
$$
a_n=\log p_K(n).
$$

Choose $D$ large enough that $Dn$ symbols of the past determine the expanding line to the accuracy needed in Lemma 7.1, and that $Dn$ symbols of the future determine the contracting line to the same accuracy.

Use the more stringent accuracy needed for words of length $2n$.

Put
$$
L=2D+2.
$$

Choose a length-$Ln$ word uniformly from the maximizing language, and choose any extension to a bi-infinite element of $K$.

Divide it into $L$ consecutive blocks of length $n$.

The joint entropy of all these blocks is $a_{Ln}$. Each block has entropy at most $a_n$.

Define the entropy deficit
$$
\Delta=La_n-a_{Ln}\ge0.
$$

At any cut between two blocks the mutual information between all blocks to the left and all blocks to the right is at most $\Delta$, by entropy subadditivity.

Consider the three cuts surrounding the middle two blocks:
$$
Dn,\qquad(D+1)n,\qquad(D+2)n.
$$

At each of these cuts the preceding $Dn$ symbols determine the quantized expanding direction up to bounded ambiguity. The succeeding $Dn$ symbols do the same for the contracting direction.

By Lemma 7.2 the corresponding label $Z_j$ can be recovered with bounded conditional entropy from either side.

The elementary inequality
$$
H(Z)\le I(P;Q)+H(Z\mid P)+H(Z\mid Q)
$$
therefore gives
$$
H(Z_j)\le\Delta+O(1).
\tag{21}
$$

Among three labels there are two of the same coordinate type.

Their locations are separated by either $n$ or $2n$ symbols. Lemma 7.1 shows that the intervening word is determined by the two labels up to its letter counts, with at most polynomially many possibilities.

There is at most one remaining length-$n$ word in the middle two blocks.

It follows that the entropy of the middle $2n$-block is at most
$$
a_n+3\Delta+O(\log n).
\tag{22}
$$

But its entropy is at least
$$
2a_n-\Delta,
\tag{23}
$$
since the other $L-2$ blocks have total entropy at most $(L-2)a_n$.

Combining the inequalities,
$$
\Delta\ge\frac14a_n-O(\log n).
$$
Thus
$$
a_{Ln}\le \left(L-\frac14\right)a_n+O(\log n).
$$

Iterating at powers of $L$, and using monotonicity of word complexity at intervening lengths, gives
$$
a_n=O(n^\alpha),
\qquad
\alpha=\frac{\log(L-1/4)}{\log L}<1.
$$

This proves (20). $\square$

The important conclusion is
$$
h_{\rm top}(K)=0.
\tag{24}
$$

The proof was purely finite and combinatorial once the analytic determinant separation was established. It did not require a stationary conditional measure or a dimension formula for a random walk.

---

# 8. The bootstrap to exact injectivity

The next step upgrades (24) dramatically.

## Lemma 8.1. Generic injectivity on every zero-entropy dominated language

Outside a set of angles of Hausdorff dimension zero, the following assertion holds simultaneously for every compact dominated zero-entropy subshift $K$.

Two past sequences occurring in $K$ with the same expanding projective direction are identical.

Likewise, two future sequences occurring in $K$ with the same contracting direction are identical.

### Proof

First fix a finite-type language $Q$ and a compact parameter arc on which $Q$ is dominated.

The analytic argument in Section 5 shows that the expanding directions attached to different pasts with different most recent symbols are nonidentical analytic functions on this arc.

The family of their differences is compact in local holomorphic topology, and no limiting difference is identically zero.

Consequently, there are uniform constants $r,C$ giving the analytic sublevel estimate of Section 5.

There are also fixed $c,C'>0$ such that the variation of the direction over a length-$n$ past cylinder is at most
$$
C'e^{-cn}
$$
uniformly on the arc.

Now let $Y\subseteq Q$ be a finite-type subshift of topological entropy at most $\eta$.

For each of its length-$n$ past words, choose one infinite extension in $Y$.

There are at most $e^{(\eta+o(1))n}$ such words.

If two infinite pasts with distinct final symbols have exactly the same expanding direction at a parameter, the two corresponding chosen extensions at length $n$ have directions at distance at most $2C'e^{-cn}$.

The analytic sublevel estimate therefore covers the exceptional parameters by
$$
e^{(2\eta+o(1))n}
$$
collections of a bounded number of intervals of length $O(e^{-cn/r})$.

The Hausdorff dimension of the exceptional set for $Y$ is at most
$$
\frac{2r\eta}{c}.
\tag{25}
$$

The crucial fact is that $r,c$ depend on the coarse language $Q$ and the fixed parameter arc, not on the smaller language $Y$.

Now take a countable union over every finite-type $Y\subseteq Q$ of entropy at most $\eta$. The bound (25) remains valid.

Every compact zero-entropy subshift inside $Q$ can be covered by finite-type outer approximations inside $Q$ of arbitrarily small entropy.

Indeed, retaining its allowed length-$m$ blocks gives a finite-type approximation of entropy at most
$$
\frac{\log p_K(m)}m,
$$
by splitting long words into disjoint blocks of length $m$.

Thus a collision in any such zero-entropy subshift belongs to the preceding exceptional sets for every $\eta>0$.

Letting $\eta\downarrow0$ proves that the union of these collision parameters has Hausdorff dimension zero.

Finally, every compact dominated language is contained in a coarse dominated finite-type language on a parameter neighborhood by persistence of cones. There are countably many possible coarse languages and countably many parameter arcs to consider.

This treats collisions between pasts with different most recent symbols.

If two different pasts have a nonempty common terminal segment, strip it using invertibility of the corresponding product. The shifted pasts still occur in the subshift.

The result for future sequences follows from the inverse family. $\square$

**This is the central bootstrap.**

An uncountable collection of potential optimizing subshifts has been handled using countably many finite-type approximations. There is no need to assume continuous dependence of the optimizing measures on the parameter.

In particular, one does not take an uncountable union of exceptional null sets indexed by the rewards.

---

# 9. From injectivity to linear word complexity

We now know that on the maximizing set $K$,

* the expanding coordinate uniquely determines the entire past;
* the contracting coordinate uniquely determines the entire future;
* their joint relation is locally ordered.

This gives a very concrete model of the dynamics.

## Lemma 9.1. Ordered coding lemma

Let a compact subshift $K$ admit continuous projective directions $u(x),s(x)$ such that

1. they are uniformly separated;
2. their relation is locally monotone as in Lemma 6.1;
3. $u$ determines the past and $s$ determines the future;
4. each shift step acts on both projective coordinates by the same orientation-preserving projective transformation, determined by the current symbol.

Then
$$
p_K(n)=O(n).
\tag{26}
$$

### Proof

We give a word-counting proof which also accounts for vertical and horizontal fibers of the ordered relation.

Consider the possible expanding lines of the distinct most recent symbols.

These are disjoint compact subsets of the projective circle, by the assumed injectivity. They therefore have a positive mutual separation $\delta$.

Let $L\ge1$ be a common Lipschitz bound for the projective generators and their inverses in the angular metric.

Choose $k_0$ such that every length-$k_0$ past cylinder has expanding projection of diameter less than
$$
r<\frac{\min(\delta,1/4)}{2L},
$$
using circumference-one coordinates on the projective circle.

I claim that if $x,x'$ have the same past word of length $n+k_0$, then every expanding direction in the shorter arc between $u(x)$ and $u(x')$ has the same past word of length $n$.

For the first symbol, this is immediate from the separation $\delta$.

Remove that symbol by the common inverse projective transformation. The image arc has length at most $Lr<1/4$, so it is still the shorter arc between its endpoints.

Those endpoints still share at least $k_0$ past symbols. Their distance is therefore at most $r$.

Repeat $n$ times.

It follows that in the cyclic order of the expanding directions, the number of consecutive runs of past labels of length $n$ is at most
$$
p_K(n+k_0).
\tag{27}
$$

The corresponding bound for future labels in the contracting coordinate is the same, after increasing $k_0$ if necessary.

Partition the projective circles into finitely many sufficiently short arcs, shorter than the uniform gap between $u$ and $s$.

On each occupied rectangle the correspondence is monotone. Traversing it in order, a change of the length-$2n$ word requires a change of either the length-$n$ past label or the length-$n$ future label.

The number of such words in the rectangle is consequently bounded by the sum of the run counts of its two coordinates.

When summing over rectangles, the contribution of the past runs is bounded by the global past run count plus a uniform constant. To see this, within a fixed expanding-coordinate arc, the corresponding contracting coordinates occur in order in its complementary interval. Splitting into contracting-coordinate arcs only cuts a bounded number of runs. The analogous statement holds interchanging the coordinates. Ties can occur at the endpoints but add at most a bounded number per grid cut.

Thus
$$
p_K(2n)\le2p_K(n+k_0)+C.
\tag{28}
$$

Set $q(n)=p_K(n+2k_0)+C$, increasing $C$ if necessary. Then (28) gives
$$
q(2n)\le2q(n).
$$
Iteration and monotonicity prove $q(n)=O(n)$, hence (26). $\square$

The coefficient $2$ in (28) is important. A crude count that loses a multiplicative factor for every local order chart would only give a higher polynomial bound.

## Lemma 9.2. Interval-exchange model

Under the same assumptions, every non-atomic ergodic invariant probability on $K$ is measurably isomorphic to a finite interval exchange.

### Proof

Use the finite collection of small order charts of the preceding proof.

Order each portion of the relation by its expanding coordinate, breaking ties by the appropriate order of the contracting coordinate. Concatenate the finitely many ordered portions to obtain a linear order on $K$.

The joint map $x\mapsto(u(x),s(x))$ is injective, so no distinct points are identified by this order.

The separated first-symbol sets and the order argument in Lemma 9.1 give finite partitions into order intervals on which the current and previous symbol are fixed.

On each such interval the shift or its inverse acts through a fixed orientation-preserving Möbius transformation on the two coordinates. Subdividing at the finitely many chart seams and their preimages gives a finite interval partition on which both the forward and the inverse transformations are order preserving on each piece.

Intersect a domain piece with the inverse image of a range piece. Forward monotonicity makes this intersection an order interval, and inverse monotonicity makes its image an order interval.

We have therefore partitioned the system into finitely many order intervals permuted by order-preserving bijections.

Restrict to the support of a non-atomic invariant probability, and send each point to the mass of the order interval preceding it.

This distribution function identifies the ordered probability space, modulo a null set of endpoints and gaps, with the Lebesgue unit interval.

On each partition element the induced transformation preserves length and order. It is therefore a translation between intervals of equal length.

The resulting map is a finite interval exchange. $\square$

This establishes the main structural conclusions in the strictly expanding case (10).

---

# 10. Removing the strict growth assumption

There are two issues.

First, a tuple may be reducible. Second, the normalized determinant of an individual generator may be exactly one. More generally, a finite-state system may have cycles with normalized determinant one.

I treat these issues together, which also extends the result to finite-memory rewards.

## 10.1. Two elementary generic exclusions

Outside an additional countable set of angles the following hold.

**First**, the products of any two distinct positive words of the same length have no common complex eigenline.

To prove this, the existence of a common projective fixed point is a polynomial resultant condition in the two matrix products, hence an analytic condition on the angle.

It is not identically satisfied.

For the complex deformation $G_j(z)$ with $z\ne0$ sufficiently small, every generator sends the disk into $z\mathbb D$. The images of this smaller disk under the different generators have the form
$$
zF_j(0)+O(z^2)
$$
and are mutually disjoint.

Their infinite forward coding is injective. Thus two different equal-length periodic words have distinct attracting fixed points.

For inverse maps on the exterior disk the images similarly approach the distinct points $F_j^{-1}(\infty)$, which are the reflections of $F_j^{-1}(0)$ across the unit circle. This proves separation of the repelling fixed points as well.

The attracting and repelling fixed points lie on opposite sides of the unit circle.

Thus the resultant is nonzero somewhere, as claimed.

**Second**, for every two nonempty words $w,c$,
$$
\operatorname{tr}(A_wA_c)
-\frac12\operatorname{tr}(A_w)\operatorname{tr}(A_c)\ne0.
\tag{29}
$$

After removing the determinant-normalizing common scalar, the left side is a polynomial in $z$. At $z=0$, the product matrices are lower triangular with zero first row and nonzero bottom right entry. The value of the expression is
$$
\frac12 d_w(0)d_c(0)\ne0.
$$

Also, outside another countable set, the trace of no nonempty product corresponds to a finite-order elliptic transformation or a parabolic transformation. Nonconstancy of its normalized trace follows from the nonzero constant term of $d_w(z)$ and the determinant-normalizing factor $z^{-|w|/2}$.

All these are countably many finite-word exclusions.

## 10.2. A finite-state formulation

Represent a finite-type constraint and a locally constant reward by a finite directed graph.

Its states record a sufficiently long finite past. An edge $e$ appends a symbol $a(e)$ and pays a reward $t_e$.

Taking a higher-block graph and shifting the reward by a fixed time offset achieves this formulation without changing invariant averages.

Restrict to a strongly connected component of the graph. Components which support no maximizing measure can be discarded.

Write $\beta$ for the maximum of the objective, and initially put
$$
B_e=e^{t_e-\beta}A_{a(e)}.
$$

Every directed cycle $c$ satisfies
$$
\sum_{e\in c}(t_e-\beta)\le0,
$$
because the determinant-one product has nonnegative logarithmic spectral radius.

The elementary graph potential lemma gives numbers $d_v$ on the vertices such that
$$
r_e=\exp(t_e-\beta+d_{\mathrm{terminal}(e)}
-d_{\mathrm{initial}(e)})\le1.
\tag{30}
$$
For example, use the maximum weights of paths to a fixed terminal vertex, with the sign convention adjusted as in (30). The absence of positive cycles makes the maxima finite.

Replace the normalized matrix of edge $e$ by
$$
B_e=r_e A_{a(e)}.
$$
This change is a scalar coboundary, so periodic products and invariant averages are unaffected.

Call a vertex critical if it belongs to a directed cycle all of whose $r_e$'s equal one.

## 10.3. Extremal norms at vertices

Unless the component is a single periodic orbit, its loop semigroup at each vertex is irreducible.

Indeed, a genuinely branching recurrent graph admits two different return paths to the same vertex with distinct first choices. Repeating them to equal lengths gives distinct equal-length symbol words, by the past-state presentation of the graph.

The first generic exclusion rules out a common invariant line.

As in Section 6 the normalized path products are uniformly bounded. The finite connecting paths now depend on the pair of vertices. Irreducibility of each loop semigroup gives a uniformly bounded set of connectors producing a definite expansion in any prescribed pair of directions, and any unbounded product could be repeated with connectors to obtain strictly positive normalized exponential growth.

Define the norm at vertex $v$ by the supremum of the Euclidean norms of products along paths starting there, applied to the input vector.

These norms satisfy
$$
\|B_e x\|_{\mathrm{terminal}(e)}
\le \|x\|_{\mathrm{initial}(e)}.
\tag{31}
$$

Every path in the support of a maximizing measure attains operator norm one between the corresponding norms, by the same subadditive argument as (13).

## 10.4. Critical vertices

Let $v$ be critical, and let $c$ be a cycle at $v$ with $r_c=1$.

Its normalized matrix $B_c=A_c$ has determinant one and maps the unit ball at $v$ into itself. It preserves the area, so it maps that ball onto itself.

By the generic trace exclusion, it is conjugate to an irrational rotation. Its invariant norm ball must be an ellipse.

If an ergodic maximizing measure visits $v$ and takes a positive-measure return path $w$ from $v$ to $v$ with $r_w<1$, then $B_w$, acting on this ellipse, has norm one and determinant less than one.

There is precisely one input projective direction on which it attains norm one, as follows by taking Euclidean coordinates for the ellipse and looking at singular vectors.

Take a recurrent occurrence of this return path. A later occurrence of the same path has the same initial direction. The product $B_W$ between the starts of these occurrences preserves the norm of that direction and sends it to itself projectively.

In ellipse coordinates, $B_W$ is a contraction with an eigenvalue of modulus one. The equality case of the Euclidean norm inequality makes it diagonal in an orthonormal basis beginning with this eigenline. In particular, it is symmetric in these coordinates.

Meanwhile $B_c$ is a rotation in these same coordinates.

For any symmetric two-dimensional matrix $S$ and rotation $R$,
$$
\operatorname{tr}(SR)=\frac12\operatorname{tr}(S)\operatorname{tr}(R).
$$
Apply this to $B_W,B_c$. Removing their scalar factors contradicts (29).

Consequently a maximizing ergodic measure visiting a critical vertex can use only return paths of scalar product one.

Every edge on such a path must have $r_e=1$.

The corresponding recurrent component has only one periodic itinerary. Otherwise two distinct equal-length loops at a vertex act as determinant-one isometries of its ellipse. They are rotations in common coordinates, share complex eigenlines, and contradict the first generic exclusion.

We have shown that the portions of the maximizing set involving critical vertices support only finitely many periodic orbits.

## 10.5. The remaining graph

Delete all critical vertices.

In the graph that remains, the product of the $r_e$'s along every path of length $n$ is at most
$$
C e^{-cn}.
$$

This follows by decomposing a path into simple cycles and a bounded-length remainder. There are finitely many simple cycles, and each has strictly subunit scalar product.

On the support of any remaining maximizing measure, (31) supplies the lower norm bound and the determinant supplies the exponential singular-value gap.

Thus this part of the maximizing Mather set is dominated.

The geometry of Section 6 applies at each vertex separately.

For the information argument of Section 7, retain the vertex as a bounded extra label. Compare words with the same initial and terminal vertex and the same edge counts. Their scalar products agree. The number of edge-count possibilities is still polynomial in the length.

For the order argument of Section 9, keep the finite vertex information in the local order charts. Alternatively, use the higher-block shift representation. A sufficiently long past and the current state determine the lift of a path, and the number of states is fixed. The run-counting argument sums over states, counting each past path at its terminal state and each future path at its initial state precisely once. The resulting recurrence is again (28), up to fixed offsets in the word lengths and an additive constant.

Adding back finitely many periodic orbits does not change linear complexity.

This establishes the claimed finite-memory version, and in particular removes condition (10) for the original full-shift problem.

---

# 11. Prescribed frequencies

This consequence is relatively short but significant.

For the determinant-one system define
$$
\mathcal L(q)=
\max\{\lambda_A(\mu):
\mu([j])=q_j\text{ for }1\le j\le k\}.
$$

This is a finite concave upper semicontinuous function on the probability simplex.

Concavity follows because Lyapunov exponents, defined by integrated logarithmic norm limits, are affine on invariant probabilities. Upper semicontinuity follows from the infimum formula for the subadditive exponent.

If $q$ is in the relative interior of the simplex, it admits a supporting affine functional.

Thus there are finite weights $t_j$ such that for every invariant measure
$$
\lambda_A(\mu)+\sum_jt_j\mu([j])
\le\mathcal L(q)+\sum_jt_jq_j.
$$

Equality holds for all the constrained maximizers at $q$.

Their supports therefore lie in a single maximizing Mather set of the weighted unconstrained problem.

Theorem 1 gives the linear bound.

If some $q_j=0$, restrict to the corresponding smaller alphabet and apply the same argument in its relative interior. There are only finitely many subalphabets, and the generic conditions and simultaneous exceptions above can be imposed on all of them.

This proves conclusion C.

The same convex-analytic argument works for finitely many prescribed block frequencies provided one takes the appropriate relative interior of their realizable rotation polytope, followed by restriction to the relevant supporting finite-type face when needed.

---

# 12. Rational frequency locking and devil's staircases

I turn to a further consequence which I find especially interesting.

Keep the matrices fixed at a good parameter. Denote
$$
P(t)=\max_\mu\left(
\lambda_A(\mu)+t\cdot q(\mu)
\right),
\qquad
q(\mu)=(\mu([1]),\ldots,\mu([k])).
$$

This is a convex Lipschitz function.

Its subdifferential is the set of frequency vectors realized by maximizing invariant measures.

For a two-matrix system, set
$$
f(t)=P(0,t).
$$
At points of differentiability the derivative is exactly the optimal proportion of uses of the second matrix.

The next argument shows why this derivative is generically locked to rational values over intervals.

## 12.1. Almost optimizing cycles

First suppose $P(t)>\max_j t_j$. Let $K_t$ be its maximizing Mather set, and let $Y_m$ be the finite-type approximation which retains the allowed length-$m$ words of $K_t$.

For large $m$, $Y_m$ is dominated.

Normalize the tuple to joint spectral radius one and take the extremal norm from Section 6. On $Y_m$ define the one-step expansion function
$$
g_t(x)=\log
\frac{\|B_{x_0}X(x)\|_*}{\|X(x)\|_*},
\tag{32}
$$
where $X(x)$ is any nonzero vector on its expanding line.

This function is nonpositive, and is zero on $K_t$. Domination and the Lipschitz property of a norm show that
$$
-Ce^{-cm}\le g_t(x)\le0
\qquad(x\in Y_m).
\tag{33}
$$
Indeed one can match the current symbol and a past of length $m-1$ by a point of $K_t$, and the change of expanding direction is exponentially small.

In particular, every periodic cycle of $Y_m$ has weighted growth within $Ce^{-cm}$ of the global optimum.

The finite graph representing $Y_m$ has at most $p_{K_t}(m-1)=O(m)$ vertices.

Thus every simple cycle has length at most $C_1m$.

Suppose that two such cycles $w,v$ have different frequency vectors $q_w,q_v$. Then
$$
\left|
\frac{\log\rho(A_w)}{|w|}
-\frac{\log\rho(A_v)}{|v|}
+t\cdot(q_w-q_v)
\right|
\le C_2e^{-cm}.
\tag{34}
$$

All components of these frequency vectors are rational, with denominators at most $C_1m$. Distinct vectors obey
$$
\|q_w-q_v\|\ge (C_1m)^{-2}.
\tag{35}
$$

Consequently (34) places $t$ in an exponentially thin neighborhood of a proper affine hyperplane.

The remaining issue is the number of such hyperplanes as $m$ grows. It is insufficient to count all words over the original alphabet.

## 12.2. Subexponential envelopes

Fix a countably describable coarse dominated finite-type language $Q$. Fix an upper bound $L$ on the linear word-complexity constant, and a positive lower bound on the direction-contraction exponent in (33).

These choices can be made in countably many classes.

Since $K_t$ has zero entropy, it is contained in a finite-type subshift $Y\subseteq Q$ of entropy at most any prescribed $\eta>0$.

All sufficiently accurate $Y_m$ are contained in this $Y$.

Therefore the number of possible cycle words of length at most $Lm$ is bounded by
$$
\exp((L\eta+o(1))m).
$$

The number of pairs in (34) is bounded by
$$
\exp((2L\eta+o(1))m).
$$

On a bounded region of reward space $\mathbb R^k$, an affine slab of width $e^{-cm}$ times a polynomial in $m$ can be covered by
$$
\exp(((k-1)c+o(1))m)
$$
balls of that diameter.

The resulting exceptional limsup set has Hausdorff dimension at most
$$
k-1+\frac{2L\eta}{c}.
$$

Take a countable union over the outer finite-type languages and the other countable bounds, keeping them fixed while $\eta$ tends to zero.

It follows that outside a set of Hausdorff dimension at most $k-1$, for all sufficiently large $m$ every simple cycle of $Y_m$ has the same frequency vector.

A graph in which every simple cycle has the same frequency vector has that frequency vector on every invariant probability: decompose stationary edge-flows into cycles.

All maximizing measures therefore have a common rational frequency vector.

If $P(t)=\max_j t_j$, Section 10 shows that the optimizing measures can also be analyzed using the finite periodic critical components and the dominated remainder. Equivalently one can first separate the closed regions where $P(t)$ equals one of the finitely many affine functions $t_j$. Their interiors already have rational slopes, and their boundaries have dimension at most $k-1$. Outside these regions the strict inequality used above holds.

## 12.3. From rational slopes to open plateaus

For every rational probability vector $q$, set
$$
b_q=\max_{\mu:q(\mu)=q}\lambda_A(\mu).
$$

The equality region
$$
C_q=\{t:P(t)=b_q+t\cdot q\}
$$
is closed and convex, because $P(t)$ is a supremum of affine functions.

There are only countably many rational $q$.

The preceding argument says that their union covers reward space up to a set of Hausdorff dimension at most $k-1$.

The boundary of each convex region has Hausdorff dimension at most $k-1$, including the possibility that the region has empty interior.

Remove all those boundaries.

We obtain the open affine regions of Theorem 3, with complement of Hausdorff dimension at most $k-1$.

In the two-matrix case one can perform the preceding slab argument directly in the single relative reward parameter. Distinct frequencies now differ by at least a polynomial inverse in the period lengths, and the slabs are just intervals. The resulting exceptional set has Hausdorff dimension zero.

This proves Theorem 3.

---

# 13. A stronger property inside each plateau

There is also a bounded-discrepancy conclusion.

Suppose $t$ lies in the interior of an affine region of $P$ with slope $q$.

For any coordinate $j$, choose $\epsilon>0$ small enough that
$$
P(t\pm\epsilon e_j)=P(t)\pm\epsilon q_j.
$$

Let $w$ be any length-$n$ maximizing word at $t$, and let $N_j(w)$ count its occurrences of symbol $j$.

The normalized product at $t$ has Euclidean norm bounded below by a positive constant, since it has extremal norm one.

The normalized products at $t+\epsilon e_j$ are uniformly bounded above.

But changing the reward multiplies the normalized product by
$$
\exp(\epsilon(N_j(w)-nq_j)).
$$
Consequently
$$
N_j(w)-nq_j\le C_\epsilon.
$$
Using the negative perturbation gives the reverse bound.

Thus
$$
\boxed{|N_j(w)-nq_j|\le C}
\tag{36}
$$
simultaneously for every maximizing word, every length, and every coordinate.

One can equally prove this for any finite collection of locally constant rewards on a common affine region of their optimization function.

This is more informative than rational asymptotic frequencies. It says the optimal strategy cannot accumulate arbitrarily large excesses or deficits of any operation.

For example, if the optimal proportions are $2/5$ and $3/5$, an optimizing trajectory cannot first use the first operation for a million steps and then compensate much later. Its discrepancy is bounded on every interval.

There is nevertheless an important logical limit. One could encode an aperiodic low-complexity sequence by concatenating the two balanced blocks
$$
01,\qquad10.
$$
The resulting frequencies are exactly $1/2$, with bounded discrepancy, while the sequence need not be periodic.

This particular encoding is a logical example, not a claim that it is an optimizer for a generic planar tuple.

---

# 14. Why the genericity condition really is necessary

Unrestricted zero entropy fails even for a strongly irreducible collection of invertible determinant-one matrices.

Consider
$$
A_0=
\begin{pmatrix}
10&0\\
0&1/10
\end{pmatrix},
\qquad
A_1=
\begin{pmatrix}
10&0\\
1&1/10
\end{pmatrix},
$$
and let $A_2$ be a rotation by an irrational multiple of $\pi$.

All three matrices have $\ell^\infty$ operator norm at most $10$.

Every length-$n$ product using only $A_0,A_1$ has top row
$$
(10^n,0).
$$
Its norm is thus exactly $10^n$.

The joint spectral radius is $10$, and **every** invariant measure supported on the full binary shift on symbols $0,1$ is maximizing.

In particular, the fair Bernoulli measure is maximizing and has entropy
$$
\log 2.
$$

The full tuple is strongly irreducible because the irrational rotation admits no nonempty finite invariant collection of projective lines.

Thus strong irreducibility of the ambient tuple does not suffice.

Moreover, $A_0$ and $A_1$ have distinct projective actions and can generate distinct products at every word length. The obstruction is their common expanding covector.

They have a direction of growth which does not record the switching decisions.

The determinant separation used in Lemma 5.1 rules out this mechanism for the optimizing subshift at generic parameters.

---

# 15. An interpretation in control and statistical mechanics

The result has an appealing interpretation beyond the technical formulation.

Take a machine with $k$ operating modes. Each mode acts linearly on a two-dimensional state. The mode choices may have different costs.

The number of possible operating schedules of length $n$ is $k^n$.

The theorem says that, generically, the number of distinct length-$n$ pieces of genuinely optimal stationary operation grows at most as
$$
Cn.
$$

That is a dramatic reduction in complexity.

At the same time the optimizer need not simply repeat a fixed cycle. An interval-exchange strategy has long-range deterministic organization and can be aperiodic.

The interval-exchange conclusion supplies a particularly concrete model. Imagine dividing an interval into finitely many pieces, rearranging the pieces by translations, and labeling them with the available operations. Iterating the rearrangement generates the optimal switching process.

There is a similar zero-temperature interpretation.

Let a measure $\mu$ receive the objective
$$
\lambda_A(\mu)+t\cdot q(\mu)+\frac1\beta h_\mu(T).
$$

As $\beta\to\infty$, the entropy reward disappears and one approaches the maximizing measures.

The results above say that the limiting ground-state system generically has very restricted complexity, even though arbitrary switching schedules are available at positive temperature.

The scalar-reward response is organized into rational plateaus, interrupted by an exceptionally thin set where the frequency need not be locked.

---

# 16. What remains open

The distinction between the following assertions is worth emphasizing.

| Assertion | Status in the argument above |
|---|---|
| Optimal schedules always include a periodic one | False in general |
| Every irreducible planar tuple has zero optimizing entropy | False |
| Almost every orientation-preserving tuple has zero optimizing entropy | Established by the argument above |
| Almost every such tuple has linear optimizing word complexity | Established by the argument above |
| The result survives arbitrary scalar reweighting | Established by the argument above |
| Prescribed frequencies force high entropy | Excluded by the constrained result |
| Almost every scalar reward has a rational optimal frequency | Established by the plateau argument |
| Almost every tuple has a periodic optimizer | Not established |
| Analogous results for unrestricted higher dimensions | Not established |

There are three further directions I would investigate.

## 16.1. The almost-everywhere finiteness problem

The new obstruction is now much narrower.

A counterexample to almost-everywhere periodic optimization, if the preceding generic results hold, would need to involve genuinely aperiodic interval-exchange behavior which survives a positive-measure set of matrix perturbations.

For almost every scalar perturbation it would additionally have to exhibit rational letter frequencies and bounded discrepancy.

One promising idea is to perturb the matrices themselves rather than just their scalar rewards.

Infinitesimal matrix perturbations test the complete invariant flag $(X,\ell)$. The first variation of the Lyapunov exponent along a dominated maximizing measure has the form
$$
\int
\frac{\ell(Tx)\,\dot A_{x_0}X(x)}
{\ell(Tx)\,A_{x_0}X(x)}
\,d\mu(x).
$$

These observables distinguish much more information about the trajectory than the individual letter counts.

If one could show that simultaneous locking of all these first variations forces periodicity of the interval-exchange coding, that would give a route toward the finiteness problem.

I do not currently have that implication.

## 16.2. Higher-dimensional systems

The planar argument uses two special facts.

First, a singular $2\times2$ matrix is rank one unless it is zero. This makes the analytic determinant test particularly effective.

Second, the boundary of a planar convex body has a one-dimensional order. The incidence relation between boundary points and supporting covectors has very low combinatorial complexity.

In higher dimensions the supporting relation lives in a higher-dimensional flag variety. The bipartite forest argument no longer applies directly.

One might instead seek a bound of the form
$$
p_K(n)\le C n^{d-1}
$$
for generic dominated $d\times d$ products, or some other polynomial function depending on dimension. There is no proof of that here.

## 16.3. A more general analytic rigidity principle

The proof suggests an abstract statement.

Suppose a family of dynamical systems satisfies:

* exponential contraction for its one-sided coding maps;
* analytic parameter dependence;
* nonidentity of the analytic germs associated with different symbolic addresses;
* an order constraint linking the two one-sided codings;
* an exponential lower bound preventing different finite words from matching both endpoint data too accurately.

Then a maximizing subsystem should have zero entropy, and its zero entropy should generically force injectivity of its own coding, leading to stronger symbolic complexity bounds.

This formulation could apply to other problems in one-dimensional dynamics, optimal transport, and ergodic optimization.

---

# 17. Summary

The broader question I chose was:

> Can optimal multiplication of planar matrices genuinely require chaotic switching?

There are exceptional examples where the answer is yes, even when the entire matrix family is strongly irreducible.

The generic conclusion developed here is much stronger in the opposite direction:
$$
\boxed{
\text{Generic optimal planar switching has at most linear word complexity.}
}
$$

The proof combines five ideas:

1. Complexify a common rotation of the matrices and use strict contraction in the disk.
2. Establish an exponential determinant separation on every dominated symbolic language.
3. Convert extremality into an ordered relation between past and future projective directions.
4. Use a finite entropy-deficit argument to obtain subexponential complexity, then bootstrap that conclusion to injective projective coding.
5. Use the resulting order structure to obtain linear complexity, interval exchanges, and rational frequency plateaus.

The most interesting step to me is the fourth. The low complexity of the optimizing language is initially a consequence of an analytic separation estimate. Once established, that low complexity becomes a tool for proving a much stronger separation property than the one we started with.

It is also the part of the original hyperbolic-surface argument that appears to have the widest potential applicability.
