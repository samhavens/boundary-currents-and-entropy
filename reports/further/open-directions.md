# Unfinished arguments

These are research leads. The finite tests can be rerun from the [index](README.md). None of them alone establishes a supporting inequality for every closed geodesic.

## Dimension four

Can a Zariski-dense Hitchin surface in $\mathrm{PSL}_4(\mathbb R)$ expose the principal ray? For an opposition-invariant support, the only candidates up to positive scaling are the two signs of

$$
\alpha_1+\alpha_3-2\alpha_2.
$$

Indeed, opposition exchanges the outer simple roots, and their three coefficients must sum to zero on the principal ray. The proposed sign is nonnegative. The unfinished argument uses entropy to rule out the opposite sign. A second proposed obstruction concerns nontrivial diagonal bends along a separating cuff of length at most $4\operatorname{arcosh}(2)$. The bound and the obstruction still need proof. Even if correct, this would only exclude one construction.

## An immersed subgroup

Consider a pair of pants with group $\langle a,b\rangle$ and equal short cuffs $B,C$. In the eigenframe of $A$, multiply the holonomy of $b$ on the right by the determinant-normalized version of

$$
\exp(s\,\operatorname{diag}(4,1,0,1,4)).
$$

This factor commutes with $A$, so the elements $a$ and $bab^{-1}$ keep their holonomies. The question is whether a further bend on the double can isolate the resulting principal subgroup using $H=2(\omega_2+\omega_3)-3(\omega_1+\omega_4)$, with $\omega_k$ the fundamental weights.

For an isolated segment, cancel opposite insertions. For the remaining lifts let $r_i$ be perpendicular distances and $\tau_i$ the foot parameters. The proposed second variation, with signs determined by the insertions, is

$$
48\sum_{i,j} e^{-|\tau_i-\tau_j|}u_i u_j
+6\sum_{i,j}e^{-2|\tau_i-\tau_j|}v_i v_j,
\qquad
u_i=\pm\sinh r_i\cosh r_i,\quad v_i=\pm\sinh^2 r_i.
$$

The attraction of this formula is that separated foot parameters would give a lower bound independent of the number of insertions. For ordered parameters with gaps at least $\delta>0$, put $K_{ij}=e^{-\lambda|\tau_i-\tau_j|}$ and $q_i=e^{-\lambda(\tau_{i+1}-\tau_i)}\le q=e^{-\lambda\delta}$. Direct triangular elimination gives

$$
z^T K^{-1} z=z_1^2+\sum_{i=1}^{m-1}\frac{(z_{i+1}-q_i z_i)^2}{1-q_i^2}
\le \frac{1+q}{1-q}\sum_i z_i^2.
$$

For the inequality, bound each squared difference by $(1+q_i)(z_{i+1}^2+q_i z_i^2)$. Thus $K\ge (1-q)I/(1+q)$. Given the proposed formula and separation, the first sum alone controls $\sum r_i^2$. The gaps are the geometric derivation, uniform separation after cancellation, and control of errors when gluing and shadowing segments at grazing angles.

A separate [six-point test](certificates/six_points.py) uses a different perturbation $D'$ in the monomial basis of $\operatorname{Sym}^4$. Take the columns of $M$ to be unit vectors at angles $i\pi/6,j\pi/6$ for $i=0,2,4$ and $j=1,3,5$. Set $T=\operatorname{Sym}^4(M)$, $A=T^{-1}D'T$ and $V_k=\sum_{a<k\le b}A_{ab}A_{ba}$ with zero-based indices. The exact output is

$$
(2V_2-3V_1)_{ij}=
\begin{pmatrix}
1280&2&1280\\
6353/4&1280&10049/1024\\
10049/1024&1280&6353/4
\end{pmatrix}.
$$

The smallest entry is $2$. Extending this finite computation to a global inequality is open here.

## Other split groups

Here is an elementary sign calculation for $B_r,C_r$ with $r\ge3$ and $D_r$ with $r\ge4$. Write $M=\rho^\vee$, whose coordinates descend by ones and end in $1,\frac12,0$ respectively. Put

$$
X=(-1,2,0,\ldots),\qquad H(y)=2y_1+y_2-cy_j,\qquad
c=(2M_1+M_2)/M_j,
$$

where $j=r$ for $B,C$ and $j=r-1$ for $D$. Then $H(M)=H(X)=0$.

Let $y=(uM\pm X)^+$ be the dominant representative for $u\ge0$. Its first two coordinates are the largest two absolute values in order. The last coordinate in type $D$ may be signed and is unused. The coordinates from $j$ through $r$ were untouched, so $y_j\le uM_j$. Writing $x=uM\pm X$, we have $2y_1+y_2\ge2x_1+x_2$. For the plus sign, swapping the first two entries improves the latter expression strictly for $u<3$. For the minus sign, replacing the second by the third improves it strictly for $u<2$. Thus $H(y)>0$ up to each respective threshold. From that threshold onward $x$ is already dominant and $H(y)=0$.

For $F_4,E_6,E_7,E_8$, the [wall calculation](certificates/weyl_walls.py) enumerates 48, 72, 126 and 240 roots respectively. For each of the two tested directions in each type, the pairing is positive at zero and every interior breakpoint and vanishes at the final breakpoint. Piecewise linearity gives the sign between breakpoints. The outstanding step in both families is to control actual products of bent holonomies uniformly.

A different [minor calculation](certificates/rank_three_minors.py) tests exponents $1,2,3,4,5,8,12,16,20,25,32$. In dimension seven there are no negative coefficients at the tested exponents from 12 onward. In dimension six, negative coefficients occur at every tested exponent. A negative coefficient alone does not imply a negative polynomial value.

## Partial Anosov representations

A possible obstruction to using the full Cartan vector under a partial Anosov hypothesis starts with a stretch pair $X,Y$ along a filling lamination. Seek strict inequality $\ell_Y(\gamma)<L\ell_X(\gamma)$ for every nontrivial closed period, while a typical leaf has limiting ratio $L$. Encode its deck steps by finitely many symbols and duplicate each symbol with an independent binary choice. Forget the extra bit in the surface quotient and add a faithful convex cocompact free-group factor.

The intended effect is positive entropy with nonzero quotient displacement on the supporting hyperplane, although any subgroup with all periods there would project trivially. This proposal still needs a complete check of the stretch equality set, the coding without cancellation and the rotation vector of the lifted process. It leaves open the analogous question for the projection onto the Anosov directions.
