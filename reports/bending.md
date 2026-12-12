**The construction works for every \(n\ge5\)**, with exactly the proposed \(X\) and the proposed sign of \(H\). In fact, the construction gives a full-dimensional normal cone at the principal ray, a stronger conclusion than exposedness alone.

The key estimates are uniform in the number of crossings and their angles. I obtained the same angle polynomial as the independent algebraic check, and the collar and Zariski-density arguments were independently checked as well.

## 1. Statement

Write
\[
\mathfrak a=\{(x_1,\ldots,x_n)\in\mathbb R^n:\textstyle\sum x_i=0\},
\qquad
M=\operatorname{diag}(n-1,n-3,\ldots,1-n).
\]
Identify diagonal matrices with vectors using the trace pairing. Let
\[
X=M^4+aM^2-\frac{\operatorname{tr}(M^4+aM^2)}n I,
\]
where
\[
a=
\begin{cases}
-17&n=5,\\
(17-3n^2)/2&n\ge6.
\end{cases}
\]
Set
\[
H=\delta_n\bigl(5M^3-(3n^2-7)M\bigr),
\qquad
\delta_5=-1,\quad \delta_n=1\quad(n\ge6).
\]

Let \(\rho_0\) be a principal Fuchsian representation of a closed hyperbolic surface, and let \(c\) be a separating simple closed geodesic. Bend along \(c\) by \(D_\epsilon=\exp(\epsilon X)\) in a principal weight basis adapted to \(c\).

**Theorem.** For each \(n\ge5\), there are \(w_0,\epsilon_0,b,C>0\), depending only on \(n\), such that if the collar of \(c\) has half-width \(w\ge w_0\) and \(0<|\epsilon|\le\epsilon_0\), then:

1. The bent representation \(\rho_\epsilon\) is Hitchin and Zariski dense in \(\mathrm{PSL}_n(\mathbb R)\).
2. For every closed geodesic \(\gamma\), putting
   \[
   S(\gamma)=\sum_{p\in\gamma\pitchfork c}\sin^2\theta_p,
   \]
   with crossings counted with multiplicity, one has
   \[
   \boxed{\quad
   \langle H,\lambda(\rho_\epsilon\gamma)\rangle
   \ge b\epsilon^2 S(\gamma).
   \quad} \tag{1}
   \]
3. In addition,
   \[
   \boxed{\quad
   \left\|\lambda(\rho_\epsilon\gamma)
          -\frac{\ell(\gamma)}2M\right\|
   \le C|\epsilon|S(\gamma).
   \quad} \tag{2}
   \]
4. Consequently the Benoist cone has a corner at the principal ray \(\mathbb R_{\ge0}M\). Its normal cone there has dimension \(n-2\), the maximal possible dimension. The ray carries positive-entropy ergodic measures.

Here \(\lambda\) denotes the decreasing logarithms of absolute eigenvalues.

In simple-root coordinates, this is precisely the ray
\[
\mathbb R_{\ge0}(1,\ldots,1).
\]

The proof follows.

## 2. The angle-uniform algebraic estimate

Use the orthonormal principal basis on \(\operatorname{Sym}^{n-1}\mathbb R^2\), indexed from \(0\) to \(n-1\). Put
\[
m_i=n-1-2i,\qquad b_i=(i+1)(n-1-i).
\]
Let \(E_{i,i+1}=\sqrt{b_i}\), with the remaining entries zero, and \(F=E^t\).

For the principal rotation \(R_\theta\) induced by the ordinary two-dimensional rotation through \(\theta/2\), choose the rotation convention giving
\[
R_\theta M R_\theta^{-1}
=\cos\theta\,M+\sin\theta(E+F).
\]
The other convention gives the same squared entries.

Write
\[
Y_\theta=R_\theta X R_\theta^{-1},
\quad
Q_n(\theta)=\sum_{i<j}(H_i-H_j)(Y_\theta)_{ij}^2.
\]

We will prove
\[
Q_n(\theta)\ge c_n\sin^2\theta, \tag{3}
\]
where the following constants work:
\[
c_5=4608,\qquad
c_n=\frac{847}{1155}n(n^2-1)(n^2-4)(n^2-9)
\quad(n\ge6).
\]

### Explicit computation

Put \(t=\sin^2\theta\), \(v=1-t\), and define
\[
e_i=2(m_i-1),\qquad
d_i=vm_i^2+t(b_i+b_{i-1}).
\]

The square of \(R_\theta M R_\theta^{-1}\) has diagonal \(d_i\), first upper diagonal
\[
\sin\theta\cos\theta\,e_i\sqrt{b_i},
\]
and second upper diagonal
\[
t\sqrt{b_ib_{i+1}}.
\]

Squaring once more and adding \(a\) times the square gives the four upper diagonals of \(Y_\theta\). More explicitly, define
\[
\begin{aligned}
r_{i,1}&=e_i(d_i+d_{i+1}+a)
+t(b_{i-1}e_{i-1}+b_{i+1}e_{i+1}),\\
r_{i,2}&=d_i+d_{i+2}+a+ve_ie_{i+1},\\
r_{i,3}&=e_i+e_{i+2},\\
r_{i,4}&=1.
\end{aligned}
\]
Then
\[
\frac{Q_n(\theta)}{t}
=\sum_{j=1}^4 f_j
\sum_{i=0}^{n-1-j}
(H_i-H_{i+j})
\left(\prod_{h=0}^{j-1}b_{i+h}\right)r_{i,j}^2,
\tag{4}
\]
with
\[
(f_1,f_2,f_3,f_4)=(v,t,t^2v,t^3).
\]
The quotient at \(t=0\) is understood polynomially.

For \(n\ge6\), set \(u=n^2-36\). Expansion of (4) gives
\[
\frac{Q_n(\theta)}{t}
=\frac{n(n^2-1)(n^2-4)(n^2-9)}{1155}
\sum_{k=0}^3 A_k t^kv^{3-k},
\tag{5}
\]
where
\[
\begin{array}{c|rrr}
k&[u^2]A_k &[u]A_k &[1]A_k\\ \hline
0&72&208&7304\\
1&207&16174&300575\\
2&510&25028&320518\\
3&15&542&847
\end{array}
\]

For completeness, the ordinary power-basis coefficients of the polynomial multiplying the prefactor in (5), writing \(N=n^2\), are
\[
\begin{aligned}
[t^0]&=8(9N^2-622N+11641),\\
[t^1]&=-(9N^2-16198N+292801),\\
[t^2]&=24(N-16)(13N-1007),\\
[t^3]&=-120(N-16)(3N-97).
\end{aligned}
\]
These identities can be checked directly from (4) by power summation. My exact arithmetic verification also used polynomial interpolation: extend each inner sum to \(i=n-1\), since all extra terms contain \(b_{n-1}=0\). Each summand has total degree at most ten in \(i,n\), so the sum has degree at most eleven in \(n\), and degree at most three in \(t\). Thus twelve integer values of \(n\) suffice to certify the identity with the generic formula for \(a\).

Since \(u\ge0\), the four coefficients satisfy
\[
A_k\ge847\binom3k.
\]
Therefore the polynomial in (5) is at least
\[
847(v+t)^3=847.
\]

For \(n=5\), using the stipulated exceptional \(a\) and reversed sign of \(H\), the exact result is
\[
\frac{Q_5(\theta)}t
=4608(88-303t+396t^2-180t^3).
\]
The derivative of the parenthesized polynomial is
\[
-303+792t-540t^2.
\]
It is strictly negative, since its discriminant is negative. The polynomial takes value \(1\) at \(t=1\).

This proves (3), including both grazing-angle limits.

## 3. Bending as a product along the unbent axis

Write the surface splitting as
\[
\Gamma=\Gamma_A*_{\langle c\rangle}\Gamma_B.
\]
In a basis adapted to the cuff,
\[
\rho_\epsilon|_{\Gamma_A}=\rho_0|_{\Gamma_A},
\qquad
\rho_\epsilon|_{\Gamma_B}
=D_\epsilon\rho_0|_{\Gamma_B}D_\epsilon^{-1}.
\]
This is well defined since \(X\) commutes with the cuff holonomy. The deformation path lies in the Hitchin component.

For a closed geodesic with \(m>0\) crossings, denote the consecutive lengths between crossings by \(l_j\). The collar lemma gives
\[
l_j\ge2w,\qquad \sum_j l_j=\ell(\gamma).
\tag{6}
\]
Indeed, consecutive cuff lifts are distinct, and the open half-width \(w\) collars of distinct lifts are disjoint.

Up to conjugacy and cyclic ordering, the bent holonomy is a product of alternating factors
\[
B_j=\exp(\sigma_j\epsilon Y_{\theta_j}),\qquad
A_j=\exp(l_jM/2),
\tag{7}
\]
where \(\sigma_j=\pm1\) alternate.

To see this directly, transport a principal frame along the original axis of \(\gamma\). At each intersection, the cuff frame differs by the rotation \(R_{\theta_j}\), up to translation along the cuff, which commutes with \(X\). The bending cocycle inserts the conjugate of \(D_\epsilon^{\sigma_j}\) there. Successive changes of the transported frame give the \(A_j\). Reversing the cuff orientation has no effect because \(X\) is even in \(M\).

Separating is important here. It gives
\[
\sum_{j=1}^m\sigma_j=0. \tag{8}
\]

If \(m=0\), the element is conjugate into a vertex group and its original spectrum is unchanged.

## 4. Uniform control of the product

Here is the estimate that prevents small crossing angles or arbitrarily many crossings from causing a problem.

For \(1\le k<n\), put
\[
L_k(\gamma)=\sum_{i=0}^{k-1}\lambda_i(\rho_\epsilon\gamma),
\qquad
b_{j,k}=\det(B_j)_{[0,k-1],[0,k-1]}.
\]

I claim that
\[
\begin{aligned}
L_k(\gamma)
={}&\frac{\ell(\gamma)}2\sum_{i<k}m_i
+\sum_j\log b_{j,k}\\
&+O_n\left(e^{-2w}\epsilon^2
\sum_j\sin^2\theta_j\right).
\end{aligned}
\tag{9}
\]

### Proof of (9)

Work in the \(k\)-th exterior power. Normalize each \(\bigwedge^k A_j\) by its largest eigenvalue. In the decomposition into the highest weight line and its orthogonal complement this becomes
\[
\begin{pmatrix}1&0\\0&T_j\end{pmatrix},
\qquad
\|T_j\|\le q=e^{-2w},
\]
because the first weight gap gives a ratio \(e^{-l_j}\).

Write
\[
\bigwedge^k B_j=
\begin{pmatrix}b_j&r_j\\s_j&U_j\end{pmatrix},
\qquad b_j=b_{j,k}.
\]
Uniformly for small \(|\epsilon|\),
\[
b_j\ge3/4,\quad \|U_j\|\le2,\quad
\|r_j\|+\|s_j\|\le C_n|\epsilon|\,z_j,
\qquad z_j=|\sin\theta_j|.
\tag{10}
\]
The last estimate follows by smoothness: the off-diagonal blocks vanish at \(\epsilon=0\) and also at \(\theta=0,\pi\) for every \(\epsilon\).

In affine projective coordinates the successive maps, indexed in action order, are
\[
v\longmapsto
T_j\frac{s_j+U_jv}{b_j+r_jv}.
\]
For small \(\epsilon\) and large \(w\), they preserve the unit ball and have Lipschitz constant at most \(C_nq<1/2\).

Their cyclic invariant sequence satisfies
\[
\|v_{j+1}\|\le C_nq(|\epsilon|z_j+\|v_j\|).
\]
Taking the cyclic \(\ell^2\) norm gives
\[
\left(\sum_j\|v_j\|^2\right)^{1/2}
\le 2C_nq|\epsilon|
\left(\sum_jz_j^2\right)^{1/2}.
\tag{11}
\]

The eigenvalue on this invariant line is the dominant one, as follows from contraction of the return map on projective space. Its normalized logarithm is
\[
\sum_j\log(b_j+r_jv_j).
\]
By (10), (11), and Cauchy–Schwarz, its difference from \(\sum_j\log b_j\) is bounded by
\[
C_n|\epsilon|\sum_jz_j\|v_j\|
\le C_n' q\epsilon^2\sum_j z_j^2.
\]
Restoring the normalization proves (9).

In particular, there is **no error proportional merely to the number of crossings**.

## 5. Local Taylor expansion and the supporting functional

For any symmetric \(Y\), the leading principal minor satisfies
\[
\log\det(e^{sY})_{[0,k-1],[0,k-1]}
=s\sum_{i<k}Y_{ii}
+\frac{s^2}{2}\sum_{i<k\le j}Y_{ij}^2+O(s^3).
\]
For \(Y=Y_\theta\), the stronger uniform formula is
\[
\log b_{j,k}
=\sigma_j\epsilon\sum_{i<k}(Y_{\theta_j})_{ii}
+\frac{\epsilon^2}{2}
 \sum_{i<k\le p}(Y_{\theta_j})_{ip}^2
+O_n(|\epsilon|^3\sin^2\theta_j).
\tag{12}
\]

Indeed, at both endpoints \(\theta=0,\pi\), the matrix \(Y_\theta=X\) is diagonal, so the logarithm is exactly linear in \(s\). Its first angular derivative vanishes there for every \(s\), since the infinitesimal rotational commutator with \(X\) has zero diagonal. Apply Taylor's theorem in \(s\) and then the second-order angular bound to the remainder.

Now
\[
\langle H,M\rangle=0,
\]
by
\[
\frac{\operatorname{tr}M^4}{\operatorname{tr}M^2}
=\frac{3n^2-7}{5}.
\]

Moreover,
\[
\sum_i H_i(Y_\theta)_{ii}=0
\qquad\text{for every }\theta.
\tag{13}
\]
For an elementary verification, let \(J\) be the basis reversal. It sends \(M\) to \(-M\) and preserves \(E+F\). Conjugating further by the alternating diagonal sign matrix negates \(E+F\). The combined operation negates \(R_\theta M R_\theta^{-1}\), and hence preserves its even polynomial \(Y_\theta\). Thus the diagonal of \(Y_\theta\) is reversal-symmetric, whereas \(H\) is reversal-antisymmetric.

Use the telescoping identity
\[
\langle H,\lambda\rangle
=\sum_{k=1}^{n-1}(H_{k-1}-H_k)L_k.
\]
Combining (9), (12), and (13) now gives the main asymptotic formula
\[
\boxed{
\begin{aligned}
\langle H,\lambda(\rho_\epsilon\gamma)\rangle
={}&\frac{\epsilon^2}{2}
\sum_j Q_n(\theta_j)\\
&+O_n\left((|\epsilon|+e^{-2w})\epsilon^2
\sum_j\sin^2\theta_j\right).
\end{aligned}}
\tag{14}
\]

Choose \(w_0\) sufficiently large and then \(\epsilon_0\) sufficiently small to make the error coefficient at most \(c_n/4\). Equation (3) proves (1) with \(b=c_n/4\).

### The stronger vector estimate

At both angular endpoints \(Y_\theta=X\), and the first angular derivative of its diagonal vanishes. Consequently,
\[
\|\operatorname{diag}Y_\theta-X\|
\le C_n\sin^2\theta.
\]
Using (8),
\[
\left\|\epsilon\sum_j\sigma_j\operatorname{diag}Y_{\theta_j}\right\|
=
\left\|\epsilon\sum_j\sigma_j
(\operatorname{diag}Y_{\theta_j}-X)\right\|
\le C_n|\epsilon|S(\gamma).
\]
The quadratic terms of (12) are \(O_n(\epsilon^2 S(\gamma))\), since all off-diagonal entries of \(Y_\theta\) are \(O_n(|\sin\theta|)\).

Applying (9) to all exterior powers and taking successive differences proves (2).

## 6. The full corner

Let \(\mathscr L_\epsilon\) be the Benoist cone, and \(P\) the orthogonal projection onto \(M^\perp\) in \(\mathfrak a\). Equations (1) and (2) imply
\[
\langle H,\lambda(\rho_\epsilon\gamma)\rangle
\ge \frac bC|\epsilon|\,
\|P\lambda(\rho_\epsilon\gamma)\|.
\]
By convexity and closure,
\[
\boxed{\quad
\langle H,x\rangle\ge d_n|\epsilon|\|Px\|
\qquad (x\in\mathscr L_\epsilon).
\quad} \tag{15}
\]
Here \(d_n=b/C>0\).

The untouched vertex group supplies the principal ray. Thus
\[
\mathscr L_\epsilon\cap\ker H=\mathbb R_{\ge0}M.
\]
Even more, for **every** \(K\in\mathfrak a\) satisfying
\[
\langle K,M\rangle=0,\qquad
\|K\|<d_n|\epsilon|,
\]
the functional \(H+K\) exposes exactly the same ray.

This is a relatively open ball of supporting functionals in the \((n-2)\)-dimensional annihilator of \(M\). Once Zariski density is established, Benoist's interior theorem gives a full-dimensional cone. The projectivized principal point is therefore a genuine corner of maximal normal dimension.

In simple-root coordinates \(\alpha_k(x)=x_{k-1}-x_k\), the explicit supporting functional is
\[
\langle H,x\rangle
=\sum_{k=1}^{n-1}
2\delta_n k(n-k)\bigl(n^2+1-5k(n-k)\bigr)\alpha_k(x).
\]
This follows by summing the first \(k\) entries of \(H\).

## 7. Zariski density by an elementary Lie algebra argument

This step can be proved without appealing to a classification of Hitchin Zariski closures.

Both vertex groups are non-elementary Fuchsian groups and thus Zariski dense in their respective principal \(\mathrm{PSL}_2\)'s. The Lie algebra \(\mathfrak g_\epsilon\) of the Zariski closure therefore contains
\[
E,F,M,\quad \operatorname{Ad}_{D_\epsilon}E.
\]

Define
\[
B(\epsilon)=[\operatorname{Ad}_{D_\epsilon}E,F].
\]
This is diagonal and belongs to \(\mathfrak g_\epsilon\).

On diagonal matrices consider the operator
\[
\mathcal D(T)=[[T,E],F].
\]
It preserves \(\mathfrak g_\epsilon\) on its diagonal subspace. In coordinates,
\[
(\mathcal DT)_i
=b_i(T_i-T_{i+1})+b_{i-1}(T_i-T_{i-1}).
\]
This is a symmetric irreducible tridiagonal matrix, hence has simple spectrum.

Let
\[
Z=M^2-\frac{\operatorname{tr}M^2}{n}I.
\]
Direct substitution gives
\[
\mathcal DZ=6Z.
\]
Also,
\[
B(0)=M,\qquad B'(0)=\mathcal DX.
\]
Consequently,
\[
\left.\frac{d}{d\epsilon}\right|_0
\langle Z,B(\epsilon)\rangle
=6\langle Z,X\rangle.
\]
The elementary discrete moments of \(M\) give
\[
\frac{\langle Z,X\rangle}{\langle Z,Z\rangle}
=a+\frac{6n^2-26}{7}
=
\begin{cases}
5/7&n=5,\\[2mm]
(67-9n^2)/14&n\ge6.
\end{cases}
\]
This is nonzero in every case.

Since \(\langle Z,B(0)\rangle=0\), it follows that the \(Z\)-component of \(B(\epsilon)\) is nonzero for all sufficiently small nonzero \(\epsilon\).

The spectral projection of \(\mathcal D\) onto its simple eigenvalue \(6\) is a polynomial in \(\mathcal D\). Applying it to \(B(\epsilon)\) proves
\[
Z\in\mathfrak g_\epsilon.
\]

Finally, on the consecutive upper matrix units, \(\operatorname{ad} Z\) has eigenvalues
\[
m_i^2-m_{i+1}^2=4(n-2-2i),
\qquad 0\le i\le n-2.
\]
They are pairwise distinct. Vandermonde interpolation applied to \(E\) and repeated brackets with \(Z\) isolates every consecutive upper matrix unit. Applying the same argument to \(F\) isolates every consecutive lower matrix unit.

These generate \(\mathfrak{sl}_n\). Therefore
\[
\boxed{\mathfrak g_\epsilon=\mathfrak{sl}_n.}
\]

In particular, there is no exceptional \(G_2\) obstruction at \(n=7\).

## 8. Positive entropy and the contact subgroup

Each complementary component of the cuff is a compact hyperbolic surface with geodesic boundary. Its fundamental group is a non-elementary convex-cocompact Fuchsian group.

The trapped geodesic flow of either component has positive topological entropy and carries an ergodic Bowen–Margulis measure of positive entropy. Every periodic orbit in that trapped set has bent Jordan projection
\[
\lambda(\rho_\epsilon\gamma)=\frac{\ell(\gamma)}2M.
\]
By periodic approximation on the trapped basic set, the corresponding mean Jordan vector of the Bowen–Margulis probability measure, using the original hyperbolic flow, is \(M/2\).

Thus the exposed ray carries positive entropy. The same conclusion holds under the usual positive Hölder time changes used to normalize Hitchin length spectra.

There is also an exact statement about the periodic contact spectrum:
\[
\langle H,\lambda(\rho_\epsilon\gamma)\rangle=0
\quad\Longleftrightarrow\quad
\gamma\text{ is conjugate into a vertex group}.
\]
The forward implication follows from (1), since every transverse intersection has strictly positive squared sine. The reverse implication follows from the bending definition.

In fact, any subgroup whose entire spectrum lies on this ray fixes a vertex of the Bass–Serre tree. All its elements are elliptic by the preceding equivalence. Their fixed subtrees intersect pairwise, since otherwise the product of two elliptic elements with disjoint fixed subtrees would be hyperbolic. The fixed subtree of any nonidentity element has at most one edge, by malnormality of the boundary cyclic groups in the vertex groups. The tree Helly property then supplies a common fixed vertex, even for an infinitely generated subgroup.

Hence every non-elementary subgroup carrying this face is contained, up to conjugacy, in one of the two principal vertex groups.

This is consistent with the proposed lifting theorem and makes its carrier conclusion particularly explicit here. The existence of these examples does not require that draft theorem.

---

**Conclusion.** The proposed construction is valid in all dimensions \(n\ge5\). The two critical ingredients are the positive polynomial (5), including the special dimension-five computation, and the cyclic \(\ell^2\) estimate (11), which keeps the collar error proportional to the total squared sine of the crossing angles. The separating-cuff cancellation then upgrades the exposed-ray estimate to a maximal-dimensional normal cone.

I find no remaining gap in the corner construction itself, subject to the standard background results on collars, Benoist cones, and convex-cocompact geodesic flows.