# An exposed segment from the split exceptional group in dimension seven

> **Unreviewed working paper.** This is an AI-generated mathematical proposal. The conclusions below are the draft’s claims. They have not been independently established. See the [research index](README.md) for scope and open questions.

**Proposed example.** In $\mathrm{PSL}_7(\mathbb R)$ one can obtain a Zariski-dense Hitchin representation with a two-dimensional exposed face carried by a split $G_2$ subgroup, and a positive-entropy ergodic mean in the relative interior of that face, off the principal ray.

The supporting equation is precisely
$$
\boxed{\alpha _1+\alpha _6-\alpha _3-\alpha _4=0.}
$$
In particular, it vanishes on $(a,b,a,a,b,a)$.

The important additional step is to make a small $G_2$ deformation **before** performing the transverse bend. The unchanged holonomy of the separating cuff gives the uniform control at grazing angles needed for this argument.

I give the proof below, including the general-dimensional quadratic calculation. The construction does not require the conjectural contact-lifting theorem in the question.

## 1. Statement and notation

Let $S$ be a closed oriented surface of genus at least two. Write
$$
\lambda(g)=(\lambda_1(g),\ldots,\lambda_n(g))
$$
for the decreasing logarithms of the absolute eigenvalues, and write
$$
\alpha_i=\lambda_i-\lambda_{i+1}.
$$
Denote the Benoist limit cone of a representation $\rho$ by $\mathscr L_\rho$.

We will construct $\rho$ and a separating simple closed geodesic $c$, with complementary subsurfaces $A,B$, such that

* $\rho$ is Hitchin and Zariski dense in $\mathrm{PSL}_7$.
* $\rho(\pi_1 A)$ is Zariski dense in a split $G_2$.
* $\rho(\pi_1 B)$ is conjugate to a principal Fuchsian subgroup.
* For
  $$
  h=(1,-1,-1,0,1,1,-1),
  $$
  one has
  $$
  \langle h,\lambda(\rho\gamma)\rangle
  \ge C\epsilon^2
  \sum_{p\in\gamma\pitchfork c}\sin^2\theta_p
  \tag{1}
  $$
  for every closed geodesic $\gamma$, with $C>0$ independent of $\gamma$.

Moreover,
$$
\boxed{\mathscr L_\rho\cap\ker h
=\mathscr L_{\rho|_{\pi_1 A}}.}
\tag{2}
$$

Here and below we identify a linear functional on logarithmic eigenvalue coordinates with its expression in simple-root coordinates.

## 2. The two bends

Choose a hyperbolic metric on $S$ for which $c$ has an embedded collar of half-width $W$, to be chosen sufficiently large. Start with the principal representation
$$
\rho_{\mathrm F}=\operatorname{Sym}^6\circ j.
$$

Use the orthonormal weight basis of the principal representation, so that
$$
M=\operatorname{diag}(6,4,2,0,-2,-4,-6).
$$

The principal group lies in the split $G_2$ acting in its standard seven-dimensional representation. Its split Cartan has logarithmic eigenvalues of the form
$$
(x+y,x,y,0,-y,-x,-x-y)
$$
in the appropriate chamber. The simple roots are therefore
$$
(y,x-y,y,y,x-y,y).
$$
This establishes the desired annihilation by $h$.

### First bend, inside $G_2$

Choose a nonseparating simple closed curve $d$ in the interior of $A$. Bend the principal representation along $d$ by $\exp(\delta Y)$, where $Y$ lies in the split $G_2$ Cartan centralizing the holonomy of $d$, outside the principal Cartan.

Call the resulting representation $\sigma_\delta$. Choose the base component of the cut surface to contain $c$. This leaves the representation on $B$ and the holonomy of $c$ exactly unchanged.

For every sufficiently small nonzero $\delta$,
$$
\overline{\sigma_\delta(\pi_1 A)}^{\,Z}=G_2.
$$

Indeed, the unbent cut subsurface contains a Zariski-dense principal subgroup. The HNN stable letter supplies the bending element in the Zariski closure, since its original value belongs to the principal group. Under the principal $\mathfrak{sl}_2$,
$$
\mathfrak g_2=V_2\oplus V_{10},
$$
where $V_m=\operatorname{Sym}^m(\mathbb R^2)$. The nonprincipal component of $Y$ generates $V_{10}$ under the principal action. Equivalently, one can use the first derivative of the conjugated principal Lie algebra at $\delta=0$.

This works also when $A$ is a one-holed torus.

### Second bend, transverse to $G_2$

In the weight basis adapted to $c$, set
$$
X=M^4-65M^2-\frac{\operatorname{tr}(M^4-65M^2)}7I.
$$
Define
$$
\rho_{\delta,\epsilon}|_{\pi_1 A}=\sigma_\delta|_{\pi_1 A},
\qquad
\rho_{\delta,\epsilon}|_{\pi_1 B}
=e^{\epsilon X}\sigma_\delta|_{\pi_1 B}e^{-\epsilon X}.
$$

Since $X$ centralizes the cuff holonomy, this defines a representation. Both deformations are paths from the principal representation, so it is Hitchin.

The order of choices will be
$$
W\text{ large},\qquad
0<|\delta|\text{ sufficiently small},\qquad
0<|\epsilon|\text{ sufficiently small}.
$$

## 3. The isolated crossing calculation

For a matrix $J$ near the identity, put
$$
p_k(J)=\det J_{[1,k],[1,k]}.
$$
For a trace-zero weight $h$, define
$$
P_h(J)=\sum_{k=1}^{n-1}(h_k-h_{k+1})\log p_k(J).
$$

Expansion of the leading principal minors gives
$$
P_h(e^{tZ})
=t\sum_i h_iZ_{ii}
+\frac{t^2}{2}\sum_{i<j}(h_i-h_j)Z_{ij}Z_{ji}
+O(t^3).
\tag{3}
$$

Indeed, for the first $k$ coordinates, the second derivative of the log determinant is
$$
\operatorname{tr}((Z^2)_{[1,k]})-
\operatorname{tr}(Z_{[1,k]}^2)
=\sum_{i\le k<j}Z_{ij}Z_{ji}.
$$

At a principal crossing of angle $\theta$, the bending generator in the geodesic frame is
$$
Z=R^{-1}XR,
$$
where $R$ is the principal image of rotation by $\theta/2$. The inverse convention for $R$ has no effect on the quadratic form.

The first derivative vanishes. In fact, we will prove below that it continues to vanish after the $G_2$ deformation.

### Exact polynomial in dimension seven

Let $u=\sin^2\theta$. For the normalized weight $h$ above, the quadratic form in (3) is
$$
\begin{aligned}
Q_h(\theta)
&=\sum_{i<j}(h_i-h_j)Z_{ij}Z_{ji}\\
&=288u(168+3631u-2220u^2-1500u^3).
\end{aligned}
\tag{4}
$$

The cubic in parentheses is concave on $[0,1]$, with endpoint values $168$ and $79$. Consequently,
$$
\boxed{Q_h(\theta)\ge 22752\sin^2\theta.}
\tag{5}
$$

For a reproducible calculation, replace $R^{-1}MR$ by the diagonally similar tridiagonal matrix $N$, indexed from $0$ to $6$, with entries
$$
N_{ii}=(6-2i)\cos\theta,\quad
N_{i,i+1}=(6-i)\sin\theta,\quad
N_{i+1,i}=(i+1)\sin\theta.
$$
Form $N^4-65N^2$ and use products of opposite entries in (3). Diagonal similarity preserves these products. The scalar correction to $X$ disappears.

I independently checked this polynomial by exact symbolic arithmetic, as did the independent algebra calculations.

## 4. Why the estimate survives the $G_2$ deformation

There are two issues here. An arbitrarily small linear error would destroy the conclusion for small $\epsilon$. An angle-independent quadratic error would destroy the conclusion at grazing crossings.

Both can be avoided.

### 4.1 Exact linear cancellation

Let $J_0$ denote the invariant split symmetric form of the principal representation. The split $G_2$ preserves $J_0$.

The diagonal entries of $X$ are invariant under reversal. Thus $X$ is self-adjoint with respect to $J_0$.

In any adapted frame of the opposite flags of $\sigma_\delta$, the Gram matrix of $J_0$ is anti-diagonal. This follows from the orthogonality relations for the flags of an orthogonal Hitchin representation.

Consequently, the matrix $Z$ of the crossing generator in that frame satisfies
$$
Z_{ii}=Z_{8-i,8-i}.
$$
Since $h_i=-h_{8-i}$,
$$
\boxed{\sum_i h_iZ_{ii}=0}
\tag{6}
$$
at every crossing, exactly.

This argument allows arbitrary independent rescalings of the adapted lines.

### 4.2 Uniform control at grazing angles

We claim that adapted crossing frames can be chosen, up to diagonal rescaling, so that
$$
Z_\delta(\theta)-Z_0(\theta)
=O(\eta(\delta)\sin\theta),
\qquad \eta(\delta)\longrightarrow0.
\tag{7}
$$

Here the surface is fixed after choosing $W$.

To prove this, normalize a lift of $c$ to the vertical geodesic with endpoints $0,\infty$ in the upper half-plane. By cuff translations, normalize the intersection point to $iy$ with
$$
1\le y\le e^{\ell(c)}.
$$
The two endpoints of the crossing geodesic are, up to orientation,
$$
-y\tan(\theta/2),\qquad y\cot(\theta/2).
$$

For $\theta$ near zero, one endpoint approaches $0$ and the other approaches $\infty$, each at scale $O(\sin\theta)$ in its respective local coordinate.

The deformed boundary flag map $\xi_\delta$ agrees with the principal map at $0,\infty$, because the cuff holonomy is unchanged. Moreover, it is equivariant for exactly the same principal diagonal matrix.

Use unipotent flag coordinates near the fixed flag at $0$. Write a small endpoint coordinate as
$$
x=e^{-k\ell(c)}v,\qquad 1\le |v|\le e^{\ell(c)}.
$$
In those coordinates conjugation back by the cuff power multiplies an entry of height $r$ by $e^{-kr\ell(c)}$.

Uniform continuity of the boundary maps in the representation parameter on the compact fundamental annulus therefore gives
$$
d(\xi_\delta(x),\xi_0(x))
\le C\eta(\delta)|x|.
$$
The same argument in the inverse coordinate applies at infinity.

The opposite flag pairs under consideration remain in a compact subset of the transverse-pair space, including the limiting cuff pairs. The map from opposite flags to their line decomposition is smooth there. Choosing local frames close to the principal frames proves (7). Reversing the endpoints handles angles near $\pi$. Angles bounded away from both endpoints follow directly by compactness.

In particular,
$$
(Z_\delta)_{ij}=O(\sin\theta)\quad(i\ne j),
$$
and
$$
Q_h(Z_\delta)=Q_h(Z_0)+O(\eta(\delta)\sin^2\theta).
\tag{8}
$$

### 4.3 Uniform Taylor remainder

The remainder in (3) satisfies the stronger bound
$$
O(|t|^3\sin^2\theta).
\tag{9}
$$

To see this, write $Z=D+U$, with $D$ diagonal and $U$ off-diagonal. For each principal minor, the log determinant of $\exp(t(D+U))$ is analytic near $t=0$. Its terms of degree zero in $U$ are exactly linear in $t$. All terms of degree one in $U$ vanish, as follows either by differentiating at a diagonal matrix or by diagonal-conjugation invariance.

The nonlinear Taylor remainder is consequently bounded by
$$
C|t|^3\|U\|^2
$$
on the bounded family of matrices here.

Combining (5)–(9), for sufficiently small $\delta,\epsilon$, every isolated crossing satisfies
$$
\boxed{P_h(e^{\pm\epsilon Z_\delta})
\ge c_0\epsilon^2\sin^2\theta}
\tag{10}
$$
for a fixed $c_0>0$. Both signs are allowed.

## 5. Controlling the interaction of all crossings

This is the global estimate. It is essential to obtain an error proportional to the **sum of squared sines**, uniformly in the number of crossings.

Fix an exterior power $\bigwedge^k$. Along the geodesic flow, use the invariant line splitting of the base representation $\sigma_\delta$. Give its lines continuous norms close to the principal norms.

In the principal case consecutive logarithmic gaps along a segment of length $L$ are $L$. By continuity of the Anosov splitting and transport on the compact set of segments of lengths in $[1,2]$, after shrinking $\delta$, the gaps are at least $L/2$ on all segments of length $L\ge1$, by concatenation.

Successive crossings have distance at least $2W$, by the collar lemma. Thus the exterior-power diagonal transports between crossings, divided by their leading diagonal entry and taken in the expanding convention, have the form
$$
D_i=\begin{pmatrix}1&0\\0&T_i\end{pmatrix},
\qquad
\|T_i\|\le q,\qquad q\le C_1e^{-W}.
\tag{11}
$$

The constant can be taken uniform as $W$ is increased, by choosing the deformation sufficiently small after fixing the surface. The local crossing frames of Section 4 and the continuously normalized frames differ by diagonal matrices uniformly close to the identity. Principal minors are unchanged under these conjugations.

Write the exterior-power jumps as
$$
J_i=\begin{pmatrix}a_i&b_i\\c_i&E_i\end{pmatrix}.
$$
With $s_i=\sin\theta_i$, they satisfy
$$
a_i=1+O(|\epsilon|),\quad E_i=I+O(|\epsilon|),
\quad
\|b_i\|+\|c_i\|\le C_2|\epsilon|s_i.
\tag{12}
$$
Furthermore $a_i=p_k(e^{\pm\epsilon Z_i})$.

The usual bending product formula is obtained by cutting the geodesic at its crossings and inserting its signed jumps into the base transports. In cyclic order, the normalized product is a product of the matrices $D_iJ_i$, indexing in the direction of matrix action.

Consider the induced projective recurrence
$$
z_{i+1}=T_i\frac{c_i+E_iz_i}{a_i+b_iz_i}.
$$
For $q$ and $|\epsilon|$ sufficiently small these maps preserve the unit ball and are uniformly contracting. They have a unique cyclic solution, which satisfies
$$
\|z_{i+1}\|\le 2q\|z_i\|+C_3q|\epsilon|s_i.
$$
Taking the cyclic $\ell^2$ norm yields
$$
\left(\sum_i\|z_i\|^2\right)^{1/2}
\le C_4q|\epsilon|\left(\sum_i s_i^2\right)^{1/2}.
\tag{13}
$$

The associated eigenvalue is the dominant one, since the projective derivative of a period is contracting. Its log differs from $\sum_i\log a_i$, after restoring the base leading transports, by at most
$$
\begin{aligned}
\sum_i|\log(a_i+b_iz_i)-\log a_i|
&\le C_5|\epsilon|\sum_i s_i\|z_i\|\\
&\le C_6q\epsilon^2\sum_i s_i^2.
\end{aligned}
\tag{14}
$$

This bound has no dependence on the number of crossings.

Sum (14) over the exterior powers with coefficients $h_k-h_{k+1}$. The base transports contribute exactly
$$
\langle h,\lambda(\sigma_\delta\gamma)\rangle=0
$$
because the base representation takes values in $G_2$.

Using (10), we obtain
$$
\langle h,\lambda(\rho_{\delta,\epsilon}\gamma)\rangle
\ge (c_0-C_7e^{-W})\epsilon^2\sum_i\sin^2\theta_i.
$$
Choose $W$ sufficiently large, then $\delta$ and $\epsilon$ sufficiently small and nonzero. This proves (1).

Geodesics disjoint from $c$, including the cuff itself, have zero pairing by the description of the two restrictions.

## 6. Zariski density in $\mathrm{PSL}_7$

The Zariski closure contains $G_2$ from the $A$ side. It also contains
$$
\operatorname{Ad}(e^{\epsilon X})\mathfrak{sl}_2
$$
at the Lie algebra level from the $B$ side.

As $G_2$-modules,
$$
\mathfrak{sl}_7
=\mathfrak g_2\oplus V_7\oplus V_{27},
$$
where
$$
\mathfrak{so}(3,4)=\mathfrak g_2\oplus V_7,
\qquad
V_{27}=\operatorname{Sym}^2_0(\mathbb R^7)
$$
using the invariant split form.

The matrix $X$ is a nonzero traceless self-adjoint matrix. For a principal raising operator $E$,
$$
\operatorname{Ad}(e^{\epsilon X})E
=E+\epsilon[X,E]+O(\epsilon^2).
$$
The commutator $[X,E]$ is nonzero and belongs to $V_{27}$.

Thus the Lie algebra of the Zariski closure has nonzero projection to $V_{27}$ for all sufficiently small nonzero $\epsilon$. Complete reducibility and multiplicity one imply that it contains $V_{27}$. The brackets of traceless self-adjoint matrices span the skew-adjoint matrices, so it contains all of $\mathfrak{sl}_7$.

This proves Zariski density.

## 7. The exposed face and the ergodic mean

For completeness, inequality (1) identifies the entire face.

Use the usual Hölder vector-valued length observable $F_\rho$ on the geodesic flow of the original hyperbolic surface, normalized so that its periodic integrals are the simple-root Jordan projections.

There is a nonnegative continuous function $f_c$ on $T^1S$ whose periodic integrals are
$$
\int_\gamma f_c=\sum_{p\in\gamma\pitchfork c}\sin^2\theta_p.
$$
For example, take a flow box of fixed small time-width around the transverse crossing section, multiply a time bump of integral one by $\sin^2\theta$, and extend by zero. The collar makes the box injective, and the squared sine makes the extension continuous at grazing directions.

Periodic approximation of invariant measures gives, for every invariant probability measure $\mu$,
$$
\langle h,\textstyle\int F_\rho\,d\mu\rangle
\ge C\epsilon^2\int f_c\,d\mu.
\tag{15}
$$

Equality on the left forces the measure to be supported on geodesics which never cross $c$ transversely. These are precisely the trapped geodesics of the two complementary cores, with the boundary orbits included.

Each core is convex cocompact. Its invariant measures are approximable by its periodic measures. The $B$-core contributes only the principal ray, which already belongs to the $A$-cone because the cut unbent part of $A$ contains principal elements.

The standard identification of the limit cone with the cone over invariant length averages now proves (2). One can also obtain this identification directly by periodic approximation and compactness, using the uniform positive lower bound on the simple-root averages from the Anosov property.

Since the $A$ subgroup is Zariski dense in $G_2$, Benoist's interior theorem gives
$$
\dim\mathscr L_{\rho|_{\pi_1 A}}=2.
$$
Since the full group is Zariski dense in $\mathrm{PSL}_7$, its limit cone has dimension six. Thus (2) is a genuine two-dimensional exposed face.

### Positive entropy off the principal ray

Choose two closed geodesics in $A$ with linearly independent Jordan projections. Choose a strictly positive convex combination of their normalized length vectors which does not lie on the principal ray. This combination lies in the relative interior of the two-dimensional cone.

The trapped geodesic flow of $A$ admits the standard symbolic suspension coding for a convex cocompact free group. On its mixing reduced-word shift, approximate the corresponding convex combination of periodic measures by full-support ergodic Markov measures of positive entropy. Explicitly, on a sufficiently high block graph, perturb the stationary edge frequencies of the combination by a small positive multiple of full-support stationary edge frequencies, and form the associated Markov chain.

Suspension, with the weights adjusted for the roof integrals, preserves convergence of the averages. Abramov's formula gives positive entropy. For sufficiently small perturbation the resulting mean remains in the relative interior and off the principal ray.

Consequently there is a positive-entropy ergodic measure $\mu$ with
$$
\boxed{
\int F_\rho\,d\mu=(a,b,a,a,b,a),
\qquad a,b>0,\quad a\ne b,
}
$$
belonging to $\partial\mathscr L_\rho$.

---

## 8. The quadratic calculation for general $n\ge5$

The proposed coefficients also work in every indicated dimension.

For $n\ge6$, put
$$
H=5M^3-(3n^2-7)M,\qquad
X=M^4+\frac{17-3n^2}{2}M^2
$$
with the scalar part of $X$ removed. Let
$$
u=\sin^2\theta,\qquad v=n^2-36,\qquad
K_n=\frac{n(n^2-1)(n^2-4)(n^2-9)}{1155}.
$$

The exact answer is
$$
Q_H=K_nu\left[
A(1-u)^3+Bu(1-u)^2+Cu^2(1-u)+Du^3
\right],
$$
where
$$
\begin{aligned}
A&=72v^2+208v+7304,\\
B&=207v^2+16174v+300575,\\
C&=510v^2+25028v+320518,\\
D&=15v^2+542v+847.
\end{aligned}
$$

All four coefficients are positive for $v\ge0$. Hence
$$
Q_H\ge K_n\min\{A,B/3,C/3,D\}\sin^2\theta.
$$

For $n=5$, with the reversed $H$ and $a=-17$, the answer is
$$
Q_H=4608u(88-303u+396u^2-180u^3).
$$
The cubic is decreasing on $[0,1]$, since its derivative has negative discriminant and negative leading coefficient. Its value at $1$ is $1$.

These identities can be verified by the same tridiagonal computation as in dimension seven. For an exact finite verification of the general formula, each coefficient of $u$ is a polynomial in $n$ of degree at most eleven. Indeed, at fixed offset $1\le j-i\le4$, the weight difference has degree at most two in $i,n$, each entry of $X$ has degree at most four, and summation increases the degree by at most one. Evaluation in twelve consecutive dimensions therefore suffices. I checked these coefficients by exact interpolation.

The principal-only bending construction then follows from the same collar proof. Zariski density in these dimensions can also be seen directly. The projection of $X$ onto the principal $V_4$ is nonzero, since the coefficient relative to the centered quadratic is
$$
\frac{2(3n^2-13)}7+a,
$$
which is nonzero for all the stated choices. The Lie algebra generated by the principal algebra and its small conjugate therefore contains $V_4$, by the multiplicity-free principal decomposition. In particular it contains the centered $M^2$. Its adjoint action separates the adjacent matrix units of the principal raising and lowering operators, generating all of $\mathfrak{sl}_n$.

This gives positive-entropy principal contacts in every $n\ge5$. Dimension seven admits the stronger off-principal construction because its supporting functional annihilates the entire split $G_2$ Cartan.

**Conclusion.** The exceptional $G_2$ possibility in the proposed contact classification is realized. The decisive features are exact self-adjoint linear cancellation, cuff-equivariant control of grazing flags, and the cyclic $\ell^2$ estimate for the interaction error. The latter two make the bending inequality uniform over the full closed-geodesic spectrum.
