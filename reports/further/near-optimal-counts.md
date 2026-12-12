# How many almost-perfect solutions are there?

> **Unreviewed working paper.** This is an AI-generated mathematical proposal. The conclusions below are the draft’s claims. They have not been independently established. See the [research index](README.md) for scope and open questions.

> Suppose a problem has exponentially many optimal solutions. If we relax the definition of optimality by a tiny amount, how much faster does the number of solutions grow?

The question for geodesics is how many closed curves come close to equality in a length inequality.

The third phenomenon below is an oscillation that persists at arbitrarily small scales.

- For a finite network with fixed costs, the typical increase in entropy is **$\varepsilon\log(1/\varepsilon)$**. There is a precise formula for the coefficient, involving a second optimization problem on the network.
- Allowing costs to depend on the duration of an excursion produces **fractional powers of $\varepsilon$**. Even specifying all the perfectly optimal solutions leaves considerable freedom in the exponent.
- In a natural class of examples, the fractional-power asymptotic has a **nonconstant periodic coefficient in $\log(1/\varepsilon)$**. This happens in an elementary problem about strings of three symbols, and it reappears in the geometry of closed curves on hyperbolic surfaces.

I also worked out the transition between the regime with only finitely many affordable mistakes and the regime with exponentially many nearly optimal solutions.

Novelty remains open.

---

# Part I. A problem about strings

## 1. The game

Consider strings of length $N$ made from the symbols

$$
0,\quad 1,\quad 2.
$$

Think of $1$ and $2$ as ordinary choices, and $0$ as entering an exceptional mode.

Every maximal run of consecutive zeros incurs a cost depending on its length.

For example, the word

$$
121\,000\,21\,0\,112\,00000\,2
$$

has three exceptional runs of lengths $3,1,5$.

If a run of length $n$ costs $c_n$, the total cost of this word is

$$
c_3+c_1+c_5.
$$

Let $Z_N(\varepsilon)$ be the number of words whose total cost is at most $\varepsilon N$.

Define

$$
h(\varepsilon)=
\lim_{N\to\infty}\frac{\log Z_N(\varepsilon)}{N}.
$$

The limit exists in the settings considered below.

When every finite run has strictly positive cost, the words that use only $1$ and $2$ are perfect solutions. There are exactly $2^N$ of them.

Thus the baseline entropy is

$$
h(0)=\log 2.
$$

The question is what happens immediately to the right of zero.

Here are three different answers.

| Cost of a zero run of length $n$ | Asymptotic entropy gain $h(\varepsilon)-\log 2$ |
|---|---|
| $1$ | $\varepsilon\log(1/\varepsilon)$ |
| $n^{-p}$, $p>0$ | A constant times $\varepsilon(\log(1/\varepsilon))^{p+1}$ |
| $e^{-\kappa n}$, $\kappa>0$ | A periodic function of $\log(1/\varepsilon)$ times $\varepsilon^{\log 2/(\log 2+\kappa)}$ |

These statements concern the leading asymptotic. I will derive the constants and the periodic function.

Already this suggests an important principle.

**Knowing the set of optimal solutions does not determine how abundant the nearly optimal solutions are.**

The difference depends on the cost of getting away from that set, including the possibility of spending a long time on an alternative route that eventually becomes very inexpensive.

---

# 2. The fundamental counting identity

Introduce a penalty parameter $q\geq 0$.

Instead of excluding words with excessive cost, assign a word $w$ the weight

$$
e^{-q C(w)}.
$$

Define the pressure

$$
P(q)=
\lim_{N\to\infty}
\frac1N\log\sum_{|w|=N}e^{-q C(w)}.
$$

At $q=0$, every word has weight one, so $P(0)=\log 3$.

As $q\to\infty$, expensive words disappear, and $P(q)\to\log2$.

The key point is that this pressure satisfies an exact scalar equation.

## Proposition 1

For bounded nonnegative run costs $c_n$, with every $c_n>0$,

$$
\boxed{
e^{P(q)}
=
2\left(1+\sum_{n\geq1}e^{-nP(q)-qc_n}\right).
}
\tag{1}
$$

### Proof

A word can be parsed, apart from a possible terminal zero run, into blocks of the form

$$
0^n b,\qquad b\in\{1,2\},\quad n\geq0.
$$

The generating function for a single such block is

$$
2z\left(1+\sum_{n\geq1}z^n e^{-qc_n}\right).
$$

An arbitrary concatenation of blocks has generating function

$$
\frac{1}
{1-2z\left(1+\sum_{n\geq1}z^n e^{-qc_n}\right)}.
$$

A possible terminal run supplies a factor analytic at the relevant positive singularity.

The smallest positive singularity is $z=e^{-P(q)}$, giving (1). $\square$

The corresponding constrained entropy satisfies

$$
\boxed{
h(\varepsilon)=\inf_{q\geq0}
\bigl(P(q)+q\varepsilon\bigr).
}
\tag{2}
$$

The upper bound follows by exponential weighting.

For the lower bound, use the probability distribution on the individual blocks given by

$$
\Pr_q(0^n b)=e^{-(n+1)P(q)-qc_n},
$$

with $c_0=0$. Equation (1) normalizes this distribution.

Independent samples of these blocks have an almost-sure limiting cost per letter $-P'(q)$. Their entropy per letter is

$$
P(q)-qP'(q).
$$

The law of large numbers gives exponentially many words with those empirical statistics. To enforce a prescribed upper bound, first use a slightly smaller mean cost, and then let the slack tend to zero.

This proves (2).

## The simplification that makes the problem tractable

Define

$$
W(q)=\sum_{n\geq1}2^{-n}e^{-qc_n}.
$$

Then

$$
\boxed{P(q)-\log2\sim W(q)\qquad(q\to\infty).}
\tag{3}
$$

To prove this, put $u=P(q)-\log2$. Equation (1) becomes

$$
e^u-1
=
\sum_{n\geq1}2^{-n}e^{-nu-qc_n}.
$$

The right side is at most $W(q)$, so $u\leq W(q)\to0$.

Furthermore,

$$
0\leq
W(q)-(e^u-1)
\leq
u\sum_{n\geq1}n2^{-n}e^{-qc_n}.
$$

The sum multiplying $u$ tends to zero by dominated convergence.

Thus $W(q)=u+o(u)$, as claimed.

Combining (2) and (3), we get the main reduction:

$$
\boxed{
h(\varepsilon)-\log2
\sim
\inf_{q\geq0}
\left\{
q\varepsilon+
\sum_{n\geq1}2^{-n}e^{-qc_n}
\right\}.
}
\tag{4}
$$

This formula is a useful general starting point. It turns the original counting problem into a one-variable asymptotic optimization problem.

The factor $2^{-n}$ has a simple interpretation. A zero run of length $n$ sacrifices the $2^n$ ordinary choices that would otherwise have been available at those positions.

---

# 3. Three different laws of near-optimality

## 3.1. Fixed cost

Suppose $c_n=1$ for every $n$.

Then

$$
W(q)=e^{-q}.
$$

Therefore

$$
h(\varepsilon)-\log2
\sim \inf_q(q\varepsilon+e^{-q}).
$$

The minimizing value is $q=\log(1/\varepsilon)$.

Keeping the next term from the exact pressure equation gives

$$
\boxed{
h(\varepsilon)
=
\log2+
\varepsilon\log\frac1\varepsilon+
\varepsilon+
O(\varepsilon^2).
}
\tag{5}
$$

This is the familiar rare-event entropy law.

There are approximately $\varepsilon N$ mistakes to distribute among $N$ possible positions. The binomial coefficient contributes the logarithmic factor.

## 3.2. Polynomially decreasing cost

Now charge

$$
c_n=n^{-p},\qquad p>0.
$$

A long exceptional run can be cheap, but it consumes space that could have been used for ordinary choices.

Write $b=\log2$. Then

$$
W(q)=\sum_{n\geq1}\exp(-bn-qn^{-p}).
$$

The largest contribution comes from values of $n$ near the minimum of

$$
f_q(x)=bx+qx^{-p}.
$$

The minimizer is

$$
x_q=\left(\frac{pq}{b}\right)^{1/(p+1)}.
$$

The minimum value is

$$
K_p q^{1/(p+1)},
$$

where

$$
K_p=(p+1)p^{-p/(p+1)}b^{p/(p+1)}.
$$

A standard discrete Laplace estimate gives

$$
\log W(q)
=
-K_p q^{1/(p+1)}
+O(\log q).
$$

For the leading term of the optimized entropy, the transition occurs at

$$
q\sim
\left(\frac{\log(1/\varepsilon)}{K_p}\right)^{p+1}.
$$

For instance, to make this rigorous, test the objective at $q$ equal to $1+\eta$ times this expression. For $q$ less than $1-\eta$ times that expression, $W(q)$ is already much larger than the proposed minimum. Then let $\eta\downarrow0$.

The result is

$$
\boxed{
h(\varepsilon)-\log2
\sim
\frac{p^p}{(p+1)^{p+1}(\log2)^p}
\varepsilon
\left(\log\frac1\varepsilon\right)^{p+1}.
}
\tag{6}
$$

In particular, the cost $c_n=1/n$ produces

$$
h(\varepsilon)-\log2
\sim
\frac{\varepsilon}{4\log2}
\left(\log\frac1\varepsilon\right)^2.
$$

The additional logarithm has an intuitive explanation. Once an exceptional run becomes affordable, the typical length of that run is itself of logarithmic order.

## 3.3. Exponentially decreasing cost

Here is the more interesting case.

Suppose

$$
c_n=e^{-\kappa n},\qquad\kappa>0.
$$

Set

$$
a=\frac{\log2}{\kappa}.
$$

One might guess that

$$
W(q)\sim Cq^{-a}
$$

by replacing the sum by an integral.

That integral approximation gets the exponent right. It misses part of the leading coefficient.

In fact, the constant generally does not exist.

---

# 4. A periodic oscillation at arbitrarily small scales

## Theorem 2

For $c_n=e^{-\kappa n}$, define

$$
A(v)=
\sum_{j\in\mathbb Z}
\exp\left(
-a(\kappa j-v)-e^{-(\kappa j-v)}
\right).
$$

This is a strictly positive, nonconstant, real-analytic periodic function of period $\kappa$.

Define a second periodic function

$$
B(v)=\inf_{x>0}
\left[
x+x^{-a}A(v+\log x)
\right].
$$

Then

$$
\boxed{
h(\varepsilon)-\log2
=
\varepsilon^{a/(a+1)}
\left[
B\left(\frac{\log(1/\varepsilon)}{a+1}\right)
+o(1)
\right].
}
\tag{7}
$$

The function $B$ is also nonconstant.

Equivalently, the power-law exponent is

$$
\boxed{
\frac{\log2}{\log2+\kappa}.
}
$$

The period of the leading coefficient as a function of $\log(1/\varepsilon)$ is $\log2+\kappa$.

### Proof

We have

$$
W(q)=\sum_{n\geq1}
\exp(-n\log2-qe^{-\kappa n}).
$$

Multiplying by $q^a$ gives

$$
q^a W(q)
=
\sum_{n\geq1}
\exp\left[
-a(\kappa n-\log q)
-e^{-(\kappa n-\log q)}
\right].
$$

The omitted terms with $n\leq0$ tend to zero exponentially fast in $q$.

Consequently,

$$
W(q)=q^{-a}\bigl(A(\log q)+o(1)\bigr).
\tag{8}
$$

Substitute

$$
q=\varepsilon^{-1/(a+1)}x
$$

into (4). Both terms in the objective acquire the same factor $\varepsilon^{a/(a+1)}$.

The remaining expression is precisely the one defining $B$.

The function $A$ has a strictly positive minimum and finite maximum, so the relevant minimizers $x$ remain in a fixed compact subset of $(0,\infty)$. The asymptotic may therefore be passed through the infimum.

It remains to establish nonconstancy.

For $k\in\mathbb Z$, put $\omega_k=2\pi k/\kappa$. The Fourier coefficients of $A$ are, up to the Fourier sign convention,

$$
\widehat A(k)
=
\frac1\kappa
\Gamma(a+i\omega_k).
$$

Indeed, unfold the periodic sum and substitute $y=e^{-z}$ in the resulting integral.

The gamma function has no zeros. Thus $A$ is nonconstant.

There is a particularly simple way of proving that the optimization cannot erase this oscillation.

Let

$$
m=\min_v A(v)>0.
$$

Then

$$
B(v)\geq\min_{x>0}(x+mx^{-a}).
$$

The function on the right has a unique minimizer

$$
x_0=(am)^{1/(a+1)}.
$$

Equality holds in this bound precisely when

$$
A(v+\log x_0)=m.
$$

There are phases where this happens and phases where it does not.

Hence $B$ is nonconstant. $\square$

## 4.1. How large is the oscillation?

I evaluated the explicit periodic function numerically, using the convergent series for $A$ and the one-dimensional optimization for $B$.

For $c_n=2^{-mn}$, the leading exponent is $1/(m+1)$.

The following are approximate sampled extrema over one period, using 128 phase samples.

| $m$ | Entropy exponent | Smallest sampled coefficient | Largest sampled coefficient |
|---:|---:|---:|---:|
| 1 | $1/2$ | 2.402233 | 2.402257 |
| 4 | $1/5$ | 1.99034 | 2.09534 |
| 8 | $1/9$ | 1.66227 | 2.02902 |
| 16 | $1/17$ | 1.38010 | 2.00685 |

For the first example, an ordinary numerical experiment would very plausibly suggest a constant leading coefficient.

For the last example, the oscillation is enormous.

This is a nice mathematical example of a subtle failure of a continuum approximation.

The integral approximation replaces a sequence of increasingly long integer-valued excursions with a continuously variable excursion length. The discreteness remains visible even after the number of solutions is exponentially large.

---

# Part II. What happens before the asymptotic regime?

The entropy calculation takes $N\to\infty$ first, followed by $\varepsilon\to0$.

That order of limits hides another interesting phenomenon.

Suppose we decrease the allowable error as the word gets longer.

At what scale does allowing a small error first produce a substantial change in the number of words?

## 5. The critical scale

For the exponentially decreasing cost, the entropy increase is of order

$$
\varepsilon^{a/(a+1)}.
$$

The total logarithmic increase in the number of words is therefore roughly

$$
N\varepsilon^{a/(a+1)}.
$$

This becomes order one when

$$
\boxed{\varepsilon\asymp N^{-1-1/a}.}
$$

At that scale, the total allowed cost is $O(N^{-1/a})$.

An affordable zero run has length approximately $\log_2 N$. There are approximately $N$ places to put it, while sacrificing its ordinary symbols costs a factor of approximately $1/N$.

These two effects balance exactly.

## Theorem 3 — The finite-size crossover

Take linear strings and charge all maximal zero runs, including boundary runs. Define

$$
\theta_N=\log_2N-\lfloor\log_2N\rfloor.
$$

For $t>0$, set

$$
\varepsilon_N=tN^{-1-1/a}.
$$

Define

$$
\lambda_j(\theta)=2^{\theta-j},
\qquad
x_j(\theta)=e^{\kappa(\theta-j)}.
$$

Finally, define

$$
F_\theta(t)=
\sum_{k\geq0}
\frac1{k!}
\sum_{j_1,\ldots,j_k\in\mathbb Z}
\left(\prod_{i=1}^{k}\lambda_{j_i}(\theta)\right)
\mathbf1_{\{\sum_i x_{j_i}(\theta)\leq t\}}.
$$

Then

$$
\boxed{
\frac{Z_N(\varepsilon_N)}{2^N}
=
F_{\theta_N}(t)
+
O_t\left(\frac{\log N}{N}\right).
}
\tag{9}
$$

The function $F_\theta(t)$ has period one in $\theta$.

For every fixed $t>0$, the normalized counts in (9) fail to have an ordinary limit as $N\to\infty$.

### Proof

Fix an ordered collection of $k$ run lengths

$$
n_1,\ldots,n_k,
\qquad
L=\sum_i n_i.
$$

The number of ways to place those runs into a word of length $N$, with at least one ordinary symbol between consecutive runs, is

$$
\binom{N-L+1}{k}.
$$

The ordinary letters can be chosen independently, so the normalized contribution is

$$
2^{-L}\binom{N-L+1}{k}.
$$

Write

$$
n_i=\lfloor\log_2N\rfloor+j_i.
$$

We then have

$$
N2^{-n_i}=\lambda_{j_i}(\theta_N)
$$

and

$$
N^{1/a}e^{-\kappa n_i}=x_{j_i}(\theta_N).
$$

For fixed $k$ and offsets $j_i$,

$$
2^{-L}\binom{N-L+1}{k}
=
\frac{\prod_i\lambda_{j_i}(\theta_N)}{k!}
\left(1+O\left(\frac{k(L+k)}N\right)\right).
$$

For bounded $t$, every affordable $j_i$ is bounded below by a constant depending only on $t$. The weights have geometric tails as $j_i\to+\infty$.

Thus summing the errors over all admissible collections gives the claimed $O_t(\log N/N)$ error.

For nonconvergence, choose a phase $\theta_*$ and integer $j$ with

$$
x_j(\theta_*)=t.
$$

The single-run term at this threshold has weight

$$
\lambda_j(\theta_*)=t^a>0.
$$

As $\theta$ crosses $\theta_*$, that contribution disappears. All simultaneous threshold crossings occur in the same direction. There are sequences of integers $N$ for which $\theta_N$ approaches this phase from either side.

The two subsequential limits are different. $\square$

## 5.1. An unexpected Poisson distribution

The expression for $F$ has a probabilistic interpretation.

For each affordable $j$, take independent Poisson random variables

$$
Y_j\sim\operatorname{Poisson}(\lambda_j(\theta)).
$$

The sum of the intensities over affordable levels is finite. Then

$$
F_\theta(t)
=
\exp\left(\sum_{x_j\leq t}\lambda_j\right)
\Pr\left\{\sum_{x_j\leq t}x_j Y_j\leq t\right\}.
$$

So a limiting problem involving exponentially many words reduces to a collection of independent Poisson counts.

The possible costs are discrete, and the distribution has jumps at finite sums of the different possible costs. These thresholds form a dense subset of the positive real axis.

The infinite-volume entropy in Theorem 2 has a smooth periodic coefficient. The finite-size transition has a much more irregular structure.

Both come from the same underlying collection of exceptional runs.

---

# Part III. An inverse problem

## 6. Can we prescribe the entropy increase?

The preceding examples suggest a natural inverse question.

> Given a function $f(\varepsilon)$ tending to zero, can one construct a sufficiently simple optimization problem whose entropy gain is asymptotic to $f(\varepsilon)$?

There is a surprisingly broad affirmative result.

An issue with the elementary run model is that the possible run lengths are integers. This forces the oscillations in Theorem 2.

We can remove those oscillations by allowing the local cost to depend on a small amount of additional information.

Here is one construction.

After a run of $n$ zeros, inspect the following $n$ symbols. If those symbols are all ordinary, use them as $n$ binary digits, with $1$ representing zero and $2$ representing one.

Let $U_n$ be the resulting binary fraction in $[0,1)$.

Take an increasing continuous function

$$
Q:[0,1]\longrightarrow[0,\infty),
\qquad
Q(0)=0,\quad Q(u)>0\quad(u>0).
$$

Charge the run the amount

$$
c=Q\bigl(2^{-n}(1+U_n)\bigr).
\tag{10}
$$

If another zero intervenes during the inspection, charge the upper endpoint $Q(2^{1-n})$ instead.

The cost is continuous as an observable on the two-sided shift when assigned at the first symbol of a run and assigned zero at a run continuing forever. It is even Hölder whenever $Q(2^{-n})$ decays exponentially.

The perfectly optimal mixed periodic words remain exactly the same as before: there are none. All ordinary words remain optimal, as does the exceptional all-zero periodic word under the continuous convention.

Define the Laplace transform

$$
W_Q(q)=\int_0^1 e^{-qQ(u)}\,du.
$$

## Proposition 4

For the modified rule (10),

$$
\boxed{
h(\varepsilon)-\log2
\sim
\inf_{q\geq0}\bigl(q\varepsilon+W_Q(q)\bigr).
}
\tag{11}
$$

### Proof

Let $A_n(q)$ be the average of $e^{-qc}$ over the $2^n$ possible ordinary binary strings following an $n$-zero run.

The dyadic intervals

$$
[2^{-n},2^{1-n}]
$$

partition $(0,1]$.

Within each interval, $A_n(q)$ is a uniform Riemann sum with $2^n$ subdivisions.

Monotonicity of $Q$ gives

$$
\left|
\sum_n2^{-n}A_n(q)-W_Q(q)
\right|
\leq
\sum_n4^{-n}e^{-qQ(2^{-n})}.
$$

The right side is $o(W_Q(q))$. To see this, note that

$$
\sum_n2^{-n}e^{-qQ(2^{-n})}\leq 2W_Q(q),
$$

split off finitely many $n$, and then use the extra factor $2^{-n}$ on the remaining tail. Each fixed term decays exponentially in $q$, while $W_Q(q)$ decays subexponentially since $Q$ approaches zero.

Now fix the positions and lengths of all zero runs in a word.

The runs for which the following $n$ letters are ordinary inspect disjoint blocks of ordinary symbols. Hence their weights average independently. The other runs use the largest cost in their interval, so their average weights are at most $A_n(q)$.

This gives an upper pressure bound by the original renewal model with run weights $A_n(q)$.

For the lower bound restrict to concatenations of two types of tiles:

- One ordinary letter.
- A run of $n$ zeros followed by exactly $n$ freely chosen ordinary letters.

These concatenations have unique parsing and realize the intended costs without interference.

If their pressure is $\log2+\Delta$, its generating equation is

$$
1=e^{-\Delta}
+\sum_{n\geq1}2^{-n}e^{-2n\Delta} A_n(q).
$$

The same dominated-convergence argument used in (3) proves

$$
\Delta\sim\sum_n2^{-n}A_n(q)\sim W_Q(q).
$$

The upper and lower pressures therefore agree to leading order.

One can recover the constrained entropy by the weighted block argument for the lower bound and exponential weighting for the upper bound. Initially restrict to finitely many allowed tile lengths, then increase that cutoff. The finite pressures converge uniformly on compact $q$-intervals, which suffices for the optimization at each fixed positive $\varepsilon$.

This proves (11). $\square$

## 6.1. Every fractional exponent, with a specified constant

Choose $Q$ so that the distribution of the costs near zero satisfies

$$
\operatorname{Leb}\{u:Q(u)\leq x\}\sim c x^\beta,
\qquad \beta>0.
$$

A standard Laplace-transform estimate gives

$$
W_Q(q)\sim c\Gamma(\beta+1)q^{-\beta}.
$$

Put $D=c\Gamma(\beta+1)$.

Direct minimization yields

$$
\boxed{
h(\varepsilon)-\log2
\sim
(\beta+1)D^{1/(\beta+1)}
\beta^{-\beta/(\beta+1)}
\varepsilon^{\beta/(\beta+1)}.
}
\tag{12}
$$

Thus for **any**

$$
0<\alpha<1,\qquad C>0,
$$

we can construct a Hölder cost rule on the same three-symbol alphabet with

$$
\boxed{h(\varepsilon)-\log2\sim C\varepsilon^\alpha.}
$$

The required parameter is

$$
\beta=\frac{\alpha}{1-\alpha}.
$$

We can also introduce logarithmic corrections by changing the distribution of small costs.

## 6.2. A more general realization result

Suppose $f$ is increasing and concave near zero, with $f(0)=0$, and is regularly varying of index $\alpha\in(0,1)$. This means

$$
\frac{f(c\varepsilon)}{f(\varepsilon)}
\longrightarrow c^\alpha
\qquad(c>0).
$$

Define its concave dual

$$
G(q)=\sup_{0\leq t\leq t_0}\bigl(f(t)-qt\bigr).
$$

Then $G$ is regularly varying at infinity of index

$$
-\frac{\alpha}{1-\alpha}.
$$

This follows by rescaling $t$ using the solution of $f(t_q)/t_q=q$ and applying the uniform convergence theorem for regular variation.

Take $\beta=\alpha/(1-\alpha)$, and choose a cost distribution near zero with cumulative distribution function

$$
\Pr(c\leq x)=
\frac{G(1/x)}{\Gamma(\beta+1)}.
$$

Extend it to a bounded positive distribution and take its quantile function as $Q$, with an asymptotically equivalent continuous strictly increasing choice if necessary.

Karamata's Laplace-transform theorem gives

$$
W_Q(q)\sim G(q).
$$

By (11) and concave duality,

$$
\boxed{h(\varepsilon)-\log2\sim f(\varepsilon).}
$$

The asymptotic equivalence passes through the infimum by squeezing $W_Q$ between $(1\pm\eta)G$, optimizing, and using regular variation.

This is a fairly broad inverse theorem. The same underlying symbolic system, the same ordinary alphabet, and the same collection of optimal periodic configurations can support all these different asymptotic laws.

---

# Part IV. What changes in an arbitrary finite network?

The preceding examples exploit costs that remember how long an exceptional run has lasted.

For ordinary finite-state optimization with fixed edge costs, the behavior is considerably more rigid.

This also produces a clean result relevant to algorithms, coding theory, statistical mechanics, and route planning.

## 7. The network problem

Let $G$ be a finite strongly connected directed graph, possibly with parallel edges.

Each edge $e$ has a traversal time $\ell_e>0$ and a real cost $c_e$.

We seek paths whose mean cost per unit time is nearly minimal.

Subtract the minimal cycle cost rate times $\ell_e$. Then use a vertex potential, as in the shortest-path algorithm for eliminating negative edges, to make the resulting edge costs nonnegative.

Indeed, after subtracting the optimal cycle rate, there are no negative cycles. If $d(v)$ denotes shortest-path distance from a fixed vertex, the transformed costs

$$
c'_e=c_e+d(\operatorname{tail}e)-d(\operatorname{head}e)
$$

are nonnegative and preserve all cycle costs.

Henceforth write $c_e\geq0$ for these normalized costs.

There is a nonempty subgraph of zero-cost edges. Its strongly connected components support all perfectly optimal recurrent trajectories.

Some of these components offer more choices per unit time than others.

Let $h_0$ be the greatest entropy per unit time of the zero-cost components, and call the components attaining it

$$
C_1,\ldots,C_r.
$$

## 7.1. A second optimization problem

An excursion from $C_i$ to $C_j$ is a path that starts in $C_i$, ends in $C_j$, has no intermediate vertex in any of the distinguished components, and is not just an internal zero-cost edge.

Let $d_{ij}$ be the minimal cost of such an excursion, or $+\infty$ if there is none.

Define

$$
\boxed{
\gamma=
\min_{i_0\to \cdots\to i_k=i_0}
\frac{d_{i_0i_1}+\cdots+d_{i_{k-1}i_k}}{k}.
}
\tag{13}
$$

The minimum is taken over cycles in this new graph of distinguished components.

Unless every cycle of the original graph has zero normalized cost, $\gamma>0$.

A zero-cost cycle of excursions would make the corresponding zero-cost components mutually reachable, contradicting their definition as distinct components.

The important point is that $\gamma$ can be smaller than the cheapest strictly positive edge cost.

## Theorem 5 — Sharp finite-network asymptotic

Let $h_*(\varepsilon)$ be the maximal entropy per unit time among trajectories with mean normalized cost at most $\varepsilon$.

Then, provided some cycle has positive normalized cost,

$$
\boxed{
h_*(\varepsilon)
=
h_0+
\frac{\varepsilon}{\gamma}
\left[
\log\frac1\varepsilon+
1+\log(\gamma\Lambda)
\right]
+o(\varepsilon).
}
\tag{14}
$$

The positive constant $\Lambda$ is explicitly computable by a Perron eigenvalue calculation on the distinguished components and their cheapest excursions.

### Proof

Define the weighted adjacency matrix

$$
A(s,q)_{uv}
=
\sum_{e:u\to v}e^{-s\ell_e-qc_e}.
$$

The pressure $P(q)$ is the unique value satisfying

$$
\rho(A(P(q),q))=1.
$$

As $q\to\infty$, it converges to $h_0$.

Let $J_i(s)$ be the internal zero-cost matrix of $C_i$, and let $J$ be the block diagonal matrix with these blocks.

At $s=h_0$, each $J_i$ has Perron root one.

Eliminate the remaining vertices by a Schur complement. Their zero-cost matrix has spectral radius strictly below one at $s=h_0$. Consequently the resulting excursion sums converge locally uniformly.

The effective matrix on the distinguished vertices is

$$
J(s)+E(s,q),
$$

where the $ij$-block of $E$ sums the weights of all excursions from $C_i$ to $C_j$.

By positivity and local convergence,

$$
E_{ij}(s,q)
=
e^{-qd_{ij}}\bigl(W_{ij}+o(1)\bigr)
$$

as $q\to\infty$ and $s\to h_0$. Here $W_{ij}$ is the endpoint matrix obtained by summing

$$
e^{-h_0\ell(\pi)}
$$

over the minimum-cost excursions $\pi$.

Choose potentials $p_i$ satisfying

$$
d_{ij}+p_j-p_i\geq\gamma.
$$

These exist by the characterization of $\gamma$ as the minimum cycle mean.

Conjugate the effective matrix by the block scalar diagonal matrix with entries $e^{-qp_i}$. It leaves $J$ unchanged and makes

$$
e^{q\gamma}E_{ij}
\longrightarrow
\begin{cases}
W_{ij},&d_{ij}+p_j-p_i=\gamma,\\
0,&d_{ij}+p_j-p_i>\gamma.
\end{cases}
$$

Choose positive left and right Perron eigenvectors $u_i,v_i$ of $J_i(h_0)$, normalized by $u_i v_i=1$.

Define

$$
T_i=-u_iJ_i'(h_0)v_i>0.
$$

The resolvent has the expansion

$$
(s-h_0)(I-J_i(s))^{-1}
\longrightarrow \frac{v_i u_i}{T_i}.
$$

At $s=P(q)$, Perron–Frobenius theory gives

$$
\rho\left((I-J(s))^{-1}E(s,q)\right)=1.
$$

Combining the rescaled limits yields

$$
P(q)-h_0\sim\Lambda e^{-\gamma q},
\tag{15}
$$

where

$$
\boxed{
\Lambda=
\rho\left(
\mathbf1_{\{d_{ij}+p_j-p_i=\gamma\}}
\frac{u_iW_{ij}v_j}{T_i}
\right).
}
$$

This spectral radius is positive because at least one minimum-mean cycle survives the rescaling.

Finally, the entropy-comparison principle for the finite-state Markov process gives

$$
h_*(\varepsilon)=
\inf_{q\geq0}(P(q)+q\varepsilon).
$$

Substitute (15). Squeezing the pressure increment between $(\Lambda\pm\eta)e^{-\gamma q}$ and then letting $\eta\downarrow0$ gives (14).

$\square$

## 7.2. A counterintuitive example

Take $k$ vertices arranged in a directed circle.

At every vertex there is a zero-cost loop. Traversing the circle is free except for one edge, which costs $c>0$. Every edge takes unit time.

A perfectly optimal infinite recurrent trajectory stays at a single vertex, so $h_0=0$.

One might expect the leading entropy coefficient to be $1/c$.

In fact the weighted adjacency matrix has Perron root

$$
1+e^{-qc/k}.
$$

Thus

$$
P(q)=\log(1+e^{-qc/k}).
$$

The constrained entropy is exactly the binary entropy function

$$
h_*(\varepsilon)=
-\frac{k\varepsilon}{c}\log\frac{k\varepsilon}{c}
-\left(1-\frac{k\varepsilon}{c}\right)
\log\left(1-\frac{k\varepsilon}{c}\right)
$$

for $k\varepsilon/c\leq1/2$.

Hence

$$
h_*(\varepsilon)
\sim
\frac{k}{c}\varepsilon\log\frac1\varepsilon.
$$

The coefficient can be made arbitrarily large while the smallest positive edge cost stays fixed.

One payment buys access to $k$ independent decisions about when to move.

That is the combinatorial meaning of the minimum cycle mean in (13).

---

# Part V. Back to hyperbolic geometry

This is where the original problem re-enters.

There is a particularly natural geometric realization of both the ordinary rare-event law and the fractional-power law.

## 8. Two ways to charge a curve for crossing a seam

Let $X$ be a closed hyperbolic surface, and let $\alpha$ be a simple closed geodesic of length $L$.

Cut the surface along $\alpha$.

Imagine two possible penalties for a long closed geodesic $\gamma$.

### The crossing penalty

Each time the geodesic crosses the seam, charge one:

$$
I(\gamma)=i(\alpha,\gamma).
$$

### The deformation penalty

Twist the surface by a fixed nonzero amount $t$ along $\alpha$, in both directions. Write the resulting metrics as $X_t,X_{-t}$.

Charge the symmetric length change

$$
D(\gamma)=
\ell_{X_t}(\gamma)+\ell_{X_{-t}}(\gamma)
-2\ell_X(\gamma).
$$

By convexity of length along twist deformations,

$$
D(\gamma)\geq0.
$$

In fact,

$$
D(\gamma)=0
\quad\Longleftrightarrow\quad
I(\gamma)=0.
$$

The two optimization problems therefore have exactly the same perfect closed geodesics.

Let

$$
h_I(\varepsilon)
=
\lim_{T\to\infty}\frac1T
\log\#\left\{
\begin{array}{l}
\text{primitive closed geodesics }\gamma,\\
\ell_X(\gamma)\leq T,\quad
I(\gamma)\leq\varepsilon\ell_X(\gamma)
\end{array}
\right\},
$$

and define $h_D(\varepsilon)$ analogously.

Let $\delta$ be the largest critical exponent of the components of the cut surface. Equivalently, it is the greatest topological entropy of the trapped geodesic flows of those components.

Then

$$
h_I(0)=h_D(0)=\delta.
$$

The following is the asymptotic distinction I obtain.

## Theorem 6 — Hard crossings versus soft crossings

Put

$$
m=
\begin{cases}
1,&\alpha\text{ is nonseparating},\\
1,&\alpha\text{ separates two components of equal entropy},\\
2,&\alpha\text{ separates two components of unequal entropy}.
\end{cases}
$$

Then

$$
\boxed{
h_I(\varepsilon)
=
\delta+\frac{\varepsilon}{m}
\log\frac1\varepsilon+O(\varepsilon).
}
\tag{16}
$$

For the symmetric twist defect,

$$
\boxed{
h_D(\varepsilon)-\delta
\asymp
\varepsilon^{m\delta/(1+m\delta)}.
}
\tag{17}
$$

The constants implicit in the second estimate can depend on the surface and the amount of twisting.

The occurrence of $m=2$ has a simple explanation. When one side has strictly greater entropy, an excursion taking advantage of the dominant side must usually cross the seam twice to return there.

This is closely related to the minimum-mean excursion calculation for networks.

---

# 9. Proof of Theorem 6

The key is an explicit geometric coding in which the deformation penalty becomes exponentially small in a winding parameter.

## 9.1. Coding by perpendicular arcs and winding numbers

A closed geodesic crossing $\alpha$ exactly $k$ times decomposes into $k$ segments in the cut surface.

Each segment has an essential relative homotopy class between boundary components. Replace it by the unique perpendicular representative, an orthogeodesic, of length $d_j$.

To recover the original closed curve, consecutive perpendicular feet must be joined along the seam with specified winding data.

Write the resulting signed displacement as

$$
u_j=n_jL+b_j,\qquad n_j\in\mathbb Z,
$$

where $b_j$ is the bounded displacement determined by the feet.

The cyclic collection of oriented orthogeodesics and winding numbers determines the closed curve.

One way to justify uniqueness is to lift to the universal cover and use the tree dual to the lifts of $\alpha$. The consecutive perpendiculars connect distinct boundary lifts, producing a reduced periodic itinerary. Its axis determines the corresponding geodesic and recovers the same relative arc classes and winding data.

The ambiguity consists of cyclic starting choices and orientation conventions. This costs at most a factor comparable to $k$ in counting.

There is a uniform positive lower bound on the $d_j$, by the embedded collar about $\alpha$.

## 9.2. A useful matrix product

Choose oriented frames along the successive seam lifts, with the normal pointing in the direction of travel.

Up to conjugacy, the holonomy is represented by the product

$$
\prod_{j=1}^{k} U(u_j) V(d_j),
$$

where

$$
U(u)=
\begin{pmatrix}
e^{u/2}&0\\
0&e^{-u/2}
\end{pmatrix},
\qquad
V(d)=
\begin{pmatrix}
\cosh(d/2)&\sinh(d/2)\\
\sinh(d/2)&\cosh(d/2)
\end{pmatrix}.
\tag{18}
$$

The first matrix moves along the seam. The second moves along the common perpendicular to the next seam lift.

Twisting changes the $u_j$ to $u_j+t$, with a consistent choice of orientations. The estimates below also work if the twisted displacement is $u_j+\eta_jt$ with $\eta_j=\pm1$.

Because $d_j$ is bounded below, every entry of $V(d_j)$ is uniformly comparable to $e^{d_j/2}$.

Expanding the trace of the product gives

$$
\boxed{
\ell_X(\gamma)=
\sum_{j=1}^{k}(d_j+|u_j|)+O(k).
}
\tag{19}
$$

The error constant is uniform over all codes.

## 9.3. The deformation penalty

The central geometric estimate is

$$
\boxed{
D(\gamma)\asymp_t
\sum_{j=1}^{k}e^{-|u_j|}.
}
\tag{20}
$$

I give a self-contained proof using the matrices rather than invoking a second derivative formula for geodesic length.

Take a large even power $N$ of the matrix product. Its trace is a sum over choices of signs $\sigma_j\in\{-1,1\}$ on a cyclic chain of length $kN$.

Each configuration has weight

$$
\prod_j
\exp\left(\frac{\sigma_j(u_j+\eta_j r)}2\right)
V(d_j)_{\sigma_j,\sigma_{j+1}}.
$$

Here the data are repeated periodically, and $r$ is the twist parameter.

If $Z(r)$ is this trace, then

$$
\frac{d^2}{dr^2}\log Z(r)
=
\operatorname{Var}_r
\left(\frac12\sum_j\eta_j\sigma_j\right).
\tag{21}
$$

Condition on the odd sites. The even signs become independent, since interactions only join neighboring sites.

The conditional odds at an even site are $e^{u_j+\eta_jr}$ multiplied by a factor uniformly bounded above and below. This uses the uniform comparability of the entries of the neighboring $V(d)$ matrices.

Hence, uniformly for $|r|\leq |t|$,

$$
\operatorname{Var}_r(\sigma_j\mid\text{odd sites})
\geq c_t e^{-|u_j|}.
$$

Conditional variance gives a lower bound on (21) by a constant times the sum over even sites. Reversing the conditioning gives the same bound over odd sites.

Integrate the resulting second derivative inequality against the triangular kernel on $[-|t|,|t|]$, and use

$$
\ell_{X_r}(\gamma)=
\lim_{N\to\infty}\frac2N\log Z(r).
$$

This proves the lower bound in (20).

For the upper bound, designate the preferred sign at each site as $\operatorname{sgn}(u_j)$, taking either sign at zero.

Relative to the weight of that preferred configuration, flipping any subset of sites costs at most

$$
\prod_{\text{flipped }j} C_t e^{-|u_j|},
$$

because each flip alters at most two neighboring transfer factors whose entry ratios are uniformly bounded.

Therefore the log trace differs from the log weight of the preferred configuration by a nonnegative amount at most

$$
C_t\sum_j e^{-|u_j|}.
$$

The log weight of the preferred configuration is affine in $r$. It cancels under the symmetric second difference.

Taking powers and dividing by $N$ proves the upper estimate in (20).

This establishes the exponential softness of a highly wound crossing.

## 9.4. The count of available arcs

For a cut component $Y$ of critical exponent $\delta_Y$, and any admissible pair of its boundary components, denote the orthogeodesic generating series by

$$
A_Y(s)=\sum_{\beta} e^{-s d(\beta)}.
$$

Then

$$
A_Y(s)\asymp \frac1{s-\delta_Y}
\qquad(s\downarrow\delta_Y).
\tag{22}
$$

One can obtain this from the orbital counting estimates of convex cocompact Fuchsian groups.

Here is the comparison. Relative arc classes correspond to double cosets of the two boundary stabilizers. For a perpendicular of length $d$, elements obtained by running $p,q$ additional turns around the respective boundaries have displacement

$$
d+L_1|p|+L_2|q|+O(1).
$$

The uniform error follows from the hyperbolic quadrilateral distance formula

$$
\cosh R
=\cosh d\cosh u\cosh v
\pm\sinh u\sinh v
$$

and the lower bound on $d$.

The two winding sums converge to bounded positive factors for $s$ near $\delta_Y>0$. Thus the orthogeodesic series is comparable to the group Poincaré series.

Exponential orbital growth gives (22).

## 9.5. Summing over the winding numbers

For the ordinary crossing penalty, introduce a multiplier $e^{-q}$ per crossing.

By (19), the winding sum at each seam is bounded above and below by positive constants times $e^{-q}$.

For the deformation penalty, (19) and (20) give the winding sum, up to fixed multiplicative constants and a fixed rescaling of $q$,

$$
\sum_{n\in\mathbb Z}
\exp\left(-s|nL+b|-qe^{-|nL+b|}\right).
$$

Uniformly in the foot displacement $b$, this is comparable to

$$
\boxed{q^{-s}.}
\tag{23}
$$

The important winding numbers are precisely those satisfying

$$
|nL+b|\approx\log q.
$$

Larger windings have a geometrically decreasing length weight. Smaller windings are suppressed by the deformation penalty.

## 9.6. The pressure transition

Let $P_I(q)$ and $P_D(q)$ denote the exponential growth rates for the weighted closed-orbit series with respective weights $e^{-qI}$ and $e^{-qD}$.

Equivalently, these are the abscissae of convergence in $s$ of the series with additional multiplier $e^{-s\ell_X}$.

For a nonseparating seam, every recurrent block can visit the component of entropy $\delta$.

For separating components of equal entropy, the arcs alternate between the two components, each contributing a factor of order $1/(s-\delta)$.

For unequal entropies, only one of each consecutive pair of arcs contributes a divergent factor at $s=\delta$.

Combining (22)–(23), and testing the resulting positive geometric series in the number of crossings, gives

$$
P_I(q)-\delta\asymp e^{-mq}
\tag{24}
$$

and

$$
P_D(q)-\delta\asymp q^{-m\delta}.
\tag{25}
$$

For (25), the first estimate from the series uses $q^{-ms}$. Testing $s=\delta+Cq^{-m\delta}$ for small and large positive $C$ replaces $q^{-ms}$ by $q^{-m\delta}(1+o(1))$.

The polynomial multiplicity from choosing starting crossings does not change the abscissa. Including powers does not change it either, because the periods are positive and the weights of powers form geometric series above the abscissa.

Finally, the variational pressure formula yields

$$
h_I(\varepsilon)=\inf_{q\geq0}(P_I(q)+q\varepsilon)
$$

and the same formula for $D$.

For $D$, this is the usual continuous length-cocycle formalism. For $I$, continuity on invariant measures follows from geodesic-current intersection. Alternatively one can construct a continuous crossing observable in a collar by distributing unit mass along each transverse traversal, with density tending to zero as the traversal becomes asymptotic to the seam.

The standard periodic approximation and entropy estimates for the mixing compact hyperbolic geodesic flow identify the constrained variational entropy with the exponential count of primitive closed orbits. Strict and weak budget inequalities give the same exponent for positive budgets by mixing with a zero-cost measure.

Optimizing (24) and (25) proves (16) and (17). $\square$

---

# Part VI. A sharper geometric phenomenon

There is one setting where I can push the geometric argument considerably further.

Take a compact hyperbolic surface $Y$ with one geodesic boundary component of length $L$.

Form its reflected double $X$ by gluing two identical copies along their boundaries.

Let $\alpha$ be the seam.

Write $\delta$ for the critical exponent of $Y$, so $0<\delta<1$. Fix a nonzero twist $t$.

The geodesics with zero symmetric deformation cost are precisely the geodesics trapped in either copy of $Y$.

We can now ask whether there is a constant $C$ such that

$$
h_D(\varepsilon)-\delta
\sim C\varepsilon^{\delta/(1+\delta)}.
$$

The calculation gives a negative answer.

## Theorem 7 — Log-periodic geometric entropy

For this reflected double, there exists a positive nonconstant periodic function $B$, of period $L$, such that

$$
\boxed{
h_D(\varepsilon)-\delta
=
\varepsilon^{\delta/(1+\delta)}
\left[
B\left(\frac{\log(1/\varepsilon)}{1+\delta}\right)
+o(1)
\right].
}
\tag{26}
$$

In particular, the quotient by the expected power of $\varepsilon$ does not converge.

I give the proof in some detail because this is the part of the investigation I find most promising.

## 10. Long perpendiculars become independent

For an oriented orthogeodesic $\beta$ in $Y$, let $x_\beta,y_\beta$ be its starting and ending feet on the seam.

Use a common arclength coordinate modulo $L$.

There is a finite positive nonatomic measure $\nu$ on the seam, with a normalization chosen so that

$$
\boxed{
(s-\delta)\sum_\beta e^{-s d_\beta}
\delta_{(x_\beta,y_\beta)}
\ \longrightarrow\
\nu\otimes\nu.
}
\tag{27}
$$

The convergence is weak convergence of finite measures.

This is the Abel form of common-perpendicular equidistribution for a convex cocompact hyperbolic surface. It follows from the counting and equidistribution theorem of Parkkonen and Paulin, or from Roblin's orbital equidistribution theorem by passing to boundary-stabilizer double cosets.

The measure $\nu$ is the appropriately normalized boundary skinning measure.

The geometric property we need is

$$
\nu\text{ is not proportional to arclength}.
\tag{28}
$$

Indeed, in the universal cover its support consists of perpendicular directions whose ideal endpoints belong to the limit set of the free convex cocompact surface group. This limit set is a Cantor set. The correspondence between the feet along a boundary lift and the ideal endpoints of its inward perpendiculars is smooth.

The resulting measure is singular with respect to arclength.

A normalization in (27) absorbs the total Bowen–Margulis mass and any choice of Patterson–Sullivan scale.

## 11. A sharper length expansion

When $d$ is large,

$$
V(d)
=
\frac{e^{d/2}}2
\begin{pmatrix}
1+e^{-d}&1-e^{-d}\\
1-e^{-d}&1+e^{-d}
\end{pmatrix}.
$$

Replacing $V(d)$ by the rank-one matrix

$$
\frac{e^{d/2}}2
\begin{pmatrix}
1&1\\1&1
\end{pmatrix}
$$

introduces a multiplicative error between $1-Ce^{-d}$ and $1+Ce^{-d}$ in every positive entry.

Because all transfer matrices are positive, the error of the product is controlled by the product of these bounds, uniformly in the winding numbers.

Put

$$
g(u)=2\log(2\cosh(u/2)).
$$

If all $d_j\geq R$, then

$$
\ell_X(\gamma)
=
\sum_j d_j-k\log4+\sum_j g(u_j)+O(ke^{-R}).
\tag{29}
$$

Similarly,

$$
D(\gamma)=
\sum_j d_t(u_j)+O(ke^{-R}),
\tag{30}
$$

where

$$
\begin{aligned}
d_t(u)
&=g(u+t)+g(u-t)-2g(u)\\
&=2\log\left(\frac{\cosh u+\cosh t}{\cosh u+1}\right).
\end{aligned}
$$

In particular,

$$
g(u)=|u|+O(e^{-|u|}),
$$

and

$$
d_t(u)=K e^{-|u|}+O(e^{-2|u|}),
\qquad
K=4(\cosh t-1)>0.
\tag{31}
$$

The constant in (31) is important for the oscillatory coefficient.

## 12. The geometric periodic function

Define

$$
f(z)=\exp(-\delta z-Ke^{-z}).
$$

For a phase $v$, put

$$
\boxed{
A(v)=
4^\delta
\int\!\!\int
\sum_{\sigma=\pm1}
\sum_{n\in\mathbb Z}
f\bigl(nL+\sigma(x-y)-v\bigr)
\,d\nu(x)d\nu(y).
}
\tag{32}
$$

The sums converge absolutely and uniformly in $v$ modulo $L$.

I claim the sharper pressure expansion is

$$
\boxed{
P_D(q)-\delta
=
q^{-\delta}\bigl(A(\log q)+o(1)\bigr).
}
\tag{33}
$$

Here are the steps justifying it.

### Step 1. Remove short arcs to leading order

Take

$$
R=3\log q.
$$

For $s-\delta\asymp q^{-\delta}$, the normalized measure of orthogeodesics shorter than $R$ is

$$
O((s-\delta)R)=o(1).
$$

This follows from the exponential orbital upper bound and partial summation.

On all-long codes, (29)–(30) produce a relative error

$$
\exp(O(kqe^{-R}))=\exp(o(k))
$$

in the weighted series.

For an upper bound allowing short arcs, replace only the long $V(d_j)$ by their rank-one approximations.

Each crossing flanked by long arcs now contributes an independent single-site length and deformation factor. The remaining sites form chains adjacent to short arcs.

There are at most twice as many remaining sites as short arcs.

On these chains the uniform variance estimate from Section 9 gives the lower bound by a constant times the sum of the corresponding $e^{-|u_j|}$. Their length has the lower bound from (19), with a constant error per exceptional site.

Consequently each such winding sum is bounded by $Cq^{-s}$.

The independent single-site winding sum is bounded below by $c q^{-s}$, uniformly in the feet. Thus replacing the exceptional contributions in this upper bound by the independent ones costs at most a fixed factor per short arc.

Multiplying the measure of the short arcs by any fixed constant preserves its $o(1)$ normalized mass.

This sandwiches the original cyclic series between all-long independent series and independent series with a vanishing additional normalized short-arc mass.

### Step 2. Sum the windings accurately

For a foot displacement $b$, the independent winding factor is

$$
G_{q,s}(b)=
\sum_{n\in\mathbb Z}
\exp\bigl(-s g(nL+b)-q d_t(nL+b)\bigr).
$$

From (31), for $s=\delta+O(q^{-\delta})$,

$$
q^\delta G_{q,s}(b)
=
\sum_{\sigma=\pm1}\sum_{n\in\mathbb Z}
f(nL+\sigma b-\log q)+o(1).
\tag{34}
$$

The error is uniform in $b$.

One proves this by restricting first to

$$
\bigl||nL+b|-\log q\bigr|\leq M,
$$

where the approximations are uniform. The longer-winding tail decreases geometrically, and the shorter-winding tail decreases superexponentially. Then let $M\to\infty$.

These normalized kernels form an equicontinuous family, uniformly bounded above and bounded away from zero.

### Step 3. Replace the arc measure by its limiting product measure

The normalized arc measure in (27) converges weakly to $\nu\otimes\nu$.

In a cyclic product of the normalized kernels in (34), fix all arc variables except one ordered pair of feet.

The dependence on this pair is a product of at most two neighboring kernels. This is an equicontinuous, uniformly positive family of test functions.

Weak convergence therefore allows us to replace the one arc measure by $\nu\otimes\nu$ at a uniform relative cost $1+o(1)$.

Perform this successively at all $k$ arcs. The resulting error factor is between

$$
(1-o(1))^k\quad\text{and}\quad(1+o(1))^k.
$$

After the replacement, the two feet of each arc are independent in the product integration. The winding kernels then decouple completely.

### Step 4. Find the abscissa of convergence

Every arc now contributes the factor

$$
\frac{q^{-\delta}}{s-\delta}
\bigl(A(\log q)+o(1)\bigr).
$$

There are two possible starting sides, and the number of crossings is even, since the seam separates the double.

These restrictions do not change the convergence threshold for the positive series in the number of crossings.

Thus convergence occurs above the threshold at which the displayed factor is one, and divergence occurs below it.

This proves (33).

## 13. The periodic coefficient cannot be constant

There is a particularly satisfying reason for this.

For $\omega_n=2\pi n/L$, the $n$-th Fourier coefficient of (32) is, up to the convention for Fourier signs,

$$
\boxed{
\widehat A(n)=
\frac{2\,4^\delta}{L}
K^{-\delta+i\omega_n}
\Gamma(\delta-i\omega_n)
|\widehat\nu(n)|^2.
}
\tag{35}
$$

The formula follows by unfolding the periodic series, exactly as in the three-symbol example.

None of the gamma factors vanish.

Since $\nu$ is not proportional to arclength, at least one of its nonzero Fourier modes is nonzero.

Consequently, $A$ is nonconstant.

Finally, optimize (33) using

$$
q=\varepsilon^{-1/(1+\delta)}x.
$$

The coefficient in (26) is

$$
B(v)=
\inf_{x>0}
\left[x+x^{-\delta}A(v+\log x)\right].
$$

The minimum argument from Theorem 2 proves again that $B$ cannot be constant.

This proves Theorem 7. $\square$

One way to interpret (35) is that **the oscillations in the number of nearly optimal closed curves contain information about the Fourier spectrum of a fractal boundary measure**.

That information is invisible if one records only the entropy $\delta$ of the perfectly optimal set.

---

# Part VII. A finite-size geometric crossover

There is an additional result in the reflected-double setting that closely parallels the elementary string problem.

Let

$$
N(T,b)=
\#\left\{\gamma:
\begin{array}{l}
\gamma\text{ primitive and oriented},\\
\ell_X(\gamma)\leq T,\\
D(\gamma)\leq bT^{-1/\delta}
\end{array}
\right\}.
$$

The number of perfect primitive curves is asymptotic to

$$
N(T,0)\sim \frac{2e^{\delta T}}{\delta T},
$$

by the prime orbit theorem applied to the two convex cocompact trapped flows.

The critical scale $T^{-1/\delta}$ again comes from setting the expected total logarithmic entropy gain equal to one.

## Theorem 8 — Geometric crossover law

Write

$$
\theta_T=\frac{\log T}{\delta}\pmod L.
$$

For each $\theta$, define a locally finite measure on positive costs by

$$
\rho_\theta=
4^\delta
\int\!\!\int
\sum_{\substack{\sigma=\pm1\\n\in\mathbb Z}}
e^{-\delta v}
\delta_{Ke^{-v}}
\,d\nu(x)d\nu(y),
$$

where

$$
v=nL+\sigma(x-y)-\theta.
$$

Here $\delta_c$ denotes a point mass at $c$.

Define

$$
\boxed{
F_\theta(b)=
\sum_{\substack{k\geq0\\ k\ {\rm even}}}
\frac{\rho_\theta^{*k}([0,b])}{k!}.
}
\tag{36}
$$

The zeroth convolution is the unit point mass at zero.

Then, for fixed $b\geq0$,

$$
\boxed{
\frac{N(T,b)}{2e^{\delta T}/(\delta T)}
=
F_{\theta_T}(b)+o(1).
}
\tag{37}
$$

This is an even-parity analogue of the Poisson expression in Theorem 3.

### Proof

I detail the counting argument to make clear the normalization, which matters here.

The cumulative version of the common-perpendicular equidistribution (27) is

$$
e^{-\delta R}
\sum_{d_\beta\leq R}
\delta_{(x_\beta,y_\beta)}
\longrightarrow
\frac1\delta\nu\otimes\nu.
\tag{38}
$$

For each fixed $k$, convolution of this estimate gives

$$
\sum_{\sum_{j=1}^k d_{\beta_j}\leq R}
\delta_{\text{feet}}
\sim
\frac{e^{\delta R}R^{k-1}}{\delta(k-1)!}
(\nu\otimes\nu)^{\otimes k}
\tag{39}
$$

in the weak sense.

To verify (39), use partial summation to see that $e^{-\delta d}$ times the arc measure, with the length coordinate divided by $R$ and total measure divided by $R$, converges to Lebesgue measure times $\nu\otimes\nu$ on the unit interval. Apply this to the first $k-1$ arcs. Count the final arc by (38).

The simplex of the first $k-1$ rescaled lengths has volume $1/(k-1)!$. Its boundary causes no problem since it has zero Lebesgue measure and the normalized orbital counts are uniformly bounded.

The estimate also permits bounded continuous adjustments of the length cutoff depending on the feet, by approximating them with step functions.

Now fix a positive even $k$.

The lower deformation bound (20) forces

$$
|u_j|\geq \frac{\log T}{\delta}-C_b
$$

for every crossing.

The contribution in which some perpendicular has length at most

$$
R_T=(2+1/\delta)\log T
$$

is negligible relative to the fixed-$k$ leading count, by the orbital upper bound and the convolution estimate. More explicitly, restricting one of the lengths to this range loses a factor $O_k(\log T/T)$.

We may therefore use (29)–(31), obtaining

$$
\ell_X(\gamma)=
\sum d_j+\sum|u_j|-k\log4+o(1),
$$

and

$$
T^{1/\delta}D(\gamma)
=
K\sum_{j=1}^k
\exp\left(-|u_j|+\frac{\log T}{\delta}\right)+o(1).
$$

Write

$$
|u_j|=\frac{\log T}{\delta}+v_j.
$$

For any bounded range of the $v_j$, these values are exactly the lattice offsets appearing in the definition of $\rho_{\theta_T}$, after separating positive and negative windings.

The cutoff for the sum of perpendicular lengths becomes

$$
\sum d_j\leq
T-\frac{k\log T}{\delta}-\sum v_j+k\log4+o(1).
$$

In (39), its exponential factor is

$$
e^{\delta T}T^{-k}4^{k\delta}
\prod e^{-\delta v_j}(1+o(1)).
$$

The polynomial factor is $T^{k-1}/(\delta(k-1)!)$.

There are two starting sides and $k$ choices of marked crossing for a primitive oriented cycle. Thus after normalizing by $2e^{\delta T}/(\delta T)$, the resulting prefactor is

$$
\frac{2}{k}\cdot
\frac{1}{\delta(k-1)!}\cdot
\frac{\delta}{2}
=
\frac1{k!}.
$$

Since the limiting feet measure is the rank-one product $\nu\otimes\nu$, each winding offset uses two independent feet, one from each adjacent arc. These pairs are independent under the limiting product measure. This gives exactly the convolution in (36).

The condition on the sum of the limiting deformation costs has a measure-zero boundary, because $\nu$ is nonatomic and any one of the marks is, with the other foot fixed, an injective function of the remaining foot on each winding branch.

It remains to justify summing over all $k$.

The elementary estimates (19)–(20) suffice. In a unit length bin at distance $d$, the number of perpendicular arcs is at most $Ce^{\delta d}$.

The constraint on the winding numbers forces

$$
|n_j|L\geq\frac{\log T}{\delta}-C'_b.
$$

The sum over winding numbers of the corresponding factors $e^{-\delta|n_j|L}$ is therefore at most $C_b/T$ per crossing.

The count for the $k$ arc lengths is bounded by the exponential cutoff factor times

$$
\frac{C^kT^{k-1}}{(k-1)!},
$$

using the number of compositions of an integer length budget into $k$ bins. A constant error per crossing is absorbed into $C^k$.

Dividing by the perfect count and accounting for the marked crossing gives a uniform bound

$$
\frac{C_b^k}{k!}.
$$

This is summable.

The contribution of powers for a fixed $k$ is negligible: such a word must repeat a shorter code, whose length is at most $T/2$. The same estimates give an upper bound $O_k(e^{\delta T/2}T^{O(k)})$ before normalization. Truncate the summable $k$-tail first.

This completes the proof. $\square$

## 14. How does this resemble the string problem?

In the string problem, the cheap exceptional blocks cost

$$
e^{-\kappa n}.
$$

In the hyperbolic surface, the cheap crossings cost approximately

$$
Ke^{-|nL+b|}.
$$

The integer $n$ describes the number of turns along the seam.

The continuous parameter $b$ comes from the feet of the two adjacent perpendicular arcs. Its distribution is controlled by the Patterson–Sullivan geometry of the two pieces.

Thus the geometric problem has a discrete winding scale together with a continuous, fractally distributed offset.

This gives a particularly nice distinction:

- In the string problem, the finite-size crossover has jumps.
- In the surface problem, the finite-size crossover is continuous in the budget, since the mark measure is nonatomic.
- Both retain periodic dependence on the logarithm of the size.

There is also a direct link between the finite-size and infinite-size formulas.

Taking the Laplace–Stieltjes transform of (36) gives

$$
\boxed{
\int_{[0,\infty)}e^{-qb}\,dF_\theta(b)
=
\cosh\left(
q^{-\delta}A(\theta+\log q)
\right).
}
\tag{40}
$$

Indeed, convolution becomes multiplication, the even factorial series becomes the hyperbolic cosine, and the transform of a single mark is

$$
\int e^{-qx}\,d\rho_\theta(x)
=
q^{-\delta}A(\theta+\log q).
$$

The same periodic function appears in both regimes.

The nonconstancy of $A$ proves that the finite-size crossover cannot be independent of the phase for every budget. It also provides a consistency check on the constants in the pressure calculation.

---

# 15. A common mathematical mechanism

The examples can now be put side by side.

| System | Perfect choices | Cost of a rare excursion | Entropy gain |
|---|---|---|---|
| Finite network | Maximal zero-cost components | Fixed effective toll $\gamma$ | $\gamma^{-1}\varepsilon\log(1/\varepsilon)$ |
| Ternary words | Ordinary binary strings | $1/n^p$ | $C_p\varepsilon\log^{p+1}(1/\varepsilon)$ |
| Ternary words | Ordinary binary strings | $e^{-\kappa n}$ | Periodically modulated $\varepsilon^{\log2/(\log2+\kappa)}$ |
| Closed curves, crossing penalty | Curves trapped off the seam | One per crossing | $m^{-1}\varepsilon\log(1/\varepsilon)$ |
| Closed curves, symmetric twist | The same trapped curves | Exponentially small in winding | $\asymp\varepsilon^{m\delta/(1+m\delta)}$ |
| Reflected hyperbolic double | Curves trapped on either side | Exponentially small in winding | Periodically modulated $\varepsilon^{\delta/(1+\delta)}$ |

The governing quantity is the supply of cheap excursions, weighted by the number of ordinary configurations they displace.

In the elementary renewal model this quantity is

$$
W(q)=\sum_n 2^{-n}e^{-qc_n}.
$$

In general, suppose that excursions of size $r$ sacrifice approximately $e^{hr}$ ordinary configurations, and their cost is $e^{-\kappa r}$.

Then the corresponding pressure increment resembles

$$
\int_0^\infty e^{-hr-qe^{-\kappa r}}\,dr.
$$

Substituting $u=qe^{-\kappa r}$ gives

$$
\sim \frac{\Gamma(h/\kappa)}{\kappa}q^{-h/\kappa}.
$$

Legendre optimization produces the exponent

$$
\boxed{\frac{h}{h+\kappa}.}
$$

A lattice of possible excursion sizes generally inserts a periodic multiplier. A continuous cost distribution can remove it.

This is a useful framework for understanding why qualitatively different near-optimality laws arise even when the optimal sets coincide.

---

# 16. What I think is worth pursuing further

There are three directions that seem particularly promising.

## A. A general inverse theorem for optimization landscapes

The three-symbol construction realizes an extremely broad class of entropy gains while preserving the same collection of optimal periodic configurations.

The natural next question is whether one can completely characterize the entropy profiles achievable by Hölder or Lipschitz cost functions with a prescribed minimizing set.

An especially interesting version asks for a fixed *unique* optimal invariant probability.

Would uniqueness impose a quantitative restriction on the abundance of nearly optimal solutions? The preceding examples indicate that uniqueness alone may be a rather weak condition.

The issue becomes related to rates of convergence of Gibbs measures at zero temperature, but the constrained entropy formulation is accessible from elementary combinatorics.

## B. Can one recover geometric information from near-optimal counts?

Equation (35) gives the magnitudes of the Fourier coefficients of a boundary measure, up to explicit factors.

For a reflected double, the near-optimality profile therefore contains the autocorrelation of the skinning measure on the boundary.

This suggests an inverse problem:

> If two hyperbolic surfaces with one geodesic boundary component have identical symmetric-twist near-optimality profiles, must their boundary skinning measures agree up to translation and reflection?

At the level of general measures, Fourier magnitudes do not determine a measure uniquely. This is the classical phase-retrieval obstruction.

Patterson–Sullivan measures come from a much more constrained family. It is conceivable that the geometric constraints give additional rigidity.

I have not proved that.

## C. A classification beyond fixed-cost and exponentially cheap excursions

A general dynamical system may have several competing optimal subsystems, each with its own family of inexpensive transitions.

The finite graph theorem uses the minimum mean of the transition costs.

The hyperbolic surface example uses the number of required rare transitions between maximal components.

A natural common generalization is to suppose the transition kernel between components has asymptotic behavior

$$
K_{ij}(q)\sim C_{ij}q^{-\beta_{ij}}
$$

or an analogous periodically modulated form.

One expects the leading pressure exponent to be

$$
\beta_*=
\min_{\text{cycles}}
\frac{\sum\beta_{ij}}{\text{number of transitions}},
$$

followed by an entropy exponent

$$
\frac{\beta_*}{1+\beta_*}.
$$

For a finite matrix of such kernels, the same diagonal conjugation and Perron argument used in Theorem 5 proves the power-law exponent under uniform positive upper and lower bounds on the coefficients.

Extending that reduction to infinite-dimensional transition operators, with singular geometric data along the component boundaries, looks like a worthwhile research problem.

---

# 17. Background and qualifications

The proofs above use standard results from several areas. These are the main relevant references.

- R. Bowen, *Symbolic dynamics for hyperbolic flows*, American Journal of Mathematics **95** (1973). Periodic orbit coding of hyperbolic flows.
- D. Ruelle, *Thermodynamic Formalism* (1978). Pressure, equilibrium measures and variational principles.
- W. Parry and M. Pollicott, *Zeta Functions and the Periodic Orbit Structure of Hyperbolic Dynamics*, Astérisque **187–188** (1990). Pressure and weighted periodic-orbit growth.
- N. H. Bingham, C. M. Goldie and J. L. Teugels, *Regular Variation* (1987). Abelian and Tauberian results used in the inverse construction.
- J.-R. Chazottes, J.-M. Gambaudo and E. Ugalde, *Zero-temperature limit of one-dimensional Gibbs states via renormalization: the case of locally constant potentials*, Ergodic Theory and Dynamical Systems **31** (2011). Related low-temperature asymptotics for finite-state systems.
- F. Bonahon, *The geometry of Teichmüller space via geodesic currents*, Inventiones Mathematicae **92** (1988). Length and intersection as continuous functionals on currents.
- S. Kerckhoff, *The Nielsen realization problem*, Annals of Mathematics **117** (1983). Convexity of length under earthquake deformations.
- T. Roblin, *Ergodicité et équidistribution en courbure négative*, Mémoires de la Société Mathématique de France **95** (2003). Orbital and periodic-orbit equidistribution.
- J. Parkkonen and F. Paulin, *Counting common perpendicular arcs in negative curvature*, Ergodic Theory and Dynamical Systems **37** (2017). The geometric equidistribution input in (27) and (38).

I used the geometric counting results in their standard convex cocompact, mixing setting. In particular, a nonelementary Fuchsian group of the type considered here has nonarithmetic length spectrum. One elementary way to see this is to diagonalize a hyperbolic element $A$ with eigenvalue $\lambda>1$ and consider an independent $B$. Then

$$
\ell(A^nB)-n\ell(A)\longrightarrow2\log|B_{11}|.
$$

If all lengths lay in one discrete additive subgroup, this difference would eventually be constant. Comparing the two trace coefficients would force $B_{11}B_{22}=1$, contradicting the choice $B_{12}B_{21}\neq0$.

The elementary word results and the graph argument can be checked independently of the geometric theory. The sharp reflected-double calculation, especially the uniform replacement of the orthogeodesic measures in cyclic products and the finite-size counting normalization, is the research-level portion that I would want independently refereed before publication.

I did not perform a literature search for priority, and I am not claiming an established open problem has been solved.

---

## My assessment

If the previous question was niche factor 100, I think the following question genuinely lands around factor 10:

> **How much does a tiny relaxation of an optimization problem increase the number of solutions, and what features of the problem determine that increase?**

It is meaningful for shortest paths, approximate algorithms, combinatorial search, statistical mechanics, symbolic dynamics, and geometry.

The result I find most compelling is that one can have the same perfect answers, the same ambient space, and even the same nominal fractional-power exponent, while the normalized count of nearly perfect answers keeps oscillating forever.

And that oscillation, first visible in a game about strings of zeros and ones, has a geometric counterpart whose Fourier coefficients remember the fractal structure of a hyperbolic surface.
