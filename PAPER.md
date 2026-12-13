# How much can overlap hide? Uniform graph approximation of GHZ entropy profiles

**Working paper · v0.1 · 13 December 2026 · AI-assisted research, not peer reviewed**  
[中文](PAPER.zh-CN.md) · [Physical tests](PHYSICS.md) · [Review and limits](REVIEW.md)

## Abstract

A product of GHZ resources gives a weighted hypergraph cut function. We ask how well one undirected graph, with arbitrary auxiliary vertices, can reproduce all its cut entropies in absolute error. With total weight one and resource size $k$, even the most favorable overlap pattern has optimal error

$$m_k=1-\frac{8}{k}\big[\ln(k/8)+1\big]+o(k^{-1}).$$

We give a finite bracket based on random terminal grouping and an extremal sequence of complete hypergraphs. For $k=4$ it puts the infimum between 0.02139 and 0.02145 bits per unit weight. We also identify networks for which separate approximation is optimal and a family where joint fitting strictly improves on it. These are statements about entropy representations. The accompanying hardware analysis tests a separate, three-party obstruction.

## 1. Model and prior work

Let $V$ be a finite set of terminals. For $e\subseteq V$ let $h_e(U)$ be one if U splits e and zero otherwise. A pure GHZ state on e contributes one bit on precisely these cuts. Products use independent local registers at shared terminals. A normalized profile is $s=\sum_{|e|=k}w_e h_e$, $w_e\ge0$, $\sum w_e=1$. Rational weights correspond to entropy per resource in a finite product. Real weights follow by continuity.

A candidate graph has nonnegative real edge capacities and any finite number of free internal vertices. Its profile $b(U)$ is the minimum total capacity separating U from the remaining terminals. Define

$$D(s)=\inf_b\max_{U\subseteq V}|s(U)-b(U)|,\qquad m_k=\inf_{V,s}D(s).$$

All terminal cuts including trivial ones are allowed. The graph is fixed across queries. We do not allow directed edges, negative capacities or a prescribed source/sink pair. The norm is absolute, not relative. Entropies use base two, while ln denotes a natural logarithm. Graph models of static holographic entropy [1–3], hypergraph models [4], average entropy inequalities [5–6] and algorithmic graph reductions [7–8] motivate the problem. Our lower bound uses the discrete maximum multiflow theorem [3, Thm. 3]. We do not assume a conjectured description of the symmetrized entropy cone.

**Connection to arithmetic tensor geometry.** For a pure finite abelian code state, Schmidt values on each cut are flat on their support by the equal coset block decomposition [9, Appendix A]. Thus logarithmic flattening rank equals entropy. In the Gaussian cut formula of that manuscript, replace log rank by the cut function s to obtain

$$G_s(z)=\sqrt{\pi/2}\,\mathbb E_g\int s(\{i:g\cdot z_i>t\})\,dt.$$

Here g is standard Gaussian. For W take the response of the function equal to one on nontrivial cuts and zero otherwise. Then $\sup_{W>0}|G_s-G_b|/W=\|s-b\|_\infty$: averaging gives one direction, and placing the sides of a maximizing cut at zero and one gives the other. This permits arbitrary placements. On general states this defines an entropy response only. No arithmetic approximation theorem is required below.

## 2. A finite bracket

Write $f(x)=1-x^k-(1-x)^k$, $y(x)=4x(1-x)$, $F=f(1/2)$, and

$$g(x)=\frac{f(x)-y(x)F}{1+y(x)}.$$

**Theorem 1.** For $k\ge4$,

$$\sup_{r\ge4,\ r\ \mathrm{even}}g(1/r)\le m_k\le \max_{0\le x\le1/2}g(x).$$

Moreover the minimum errors of the normalized complete k-uniform hypergraphs decrease weakly to $m_k$ as terminal count tends to infinity.

**Symmetrization.** Add isolated terminals to any instance and its approximant. Permute all labels jointly and average. Graph profiles are closed under positive sums: identify equally labeled terminals of otherwise disjoint graphs so the internal minimizations separate. The target becomes the normalized complete profile and the sup error cannot increase. Applying this also to complete instances proves monotonicity and the limit statement. It does not force the approximating graph to lack internal vertices.

**Lower bound.** For any graph with r terminals let $B_j$ be its mean cut value at size j. The maximum multiflow saturates every singleton cut simultaneously. Its total pair flow is $r B_1/2$. A fixed pair is separated by a random j-set with probability $2j(r-j)/(r(r-1))$. Each crossing flow lower bounds the cut capacity in aggregate. Hence

$$ B_j\ge\frac{j(r-j)}{r-1} B_1.$$

Color each original terminal independently and uniformly with one of r colors, merging each color into one terminal. Empty colors are isolated. For any union of j colors the expected target equals $f(j/r)$, because each hyperedge has k distinct labels. Every grouped cut has error at most the original error t. Take expectations and set $j=r/2$. Then $F+t\ge(f(1/r)-t)/y(1/r)$, proving the lower bound.

**Upper bound.** On n terminals the complete hypergraph at cut fraction $x=j/n$ differs from f by at most $\binom{k}{2}/n$, by coupling sampling without replacement to sampling with replacement until a collision. Write $M=\max g$. A complete graph of edge capacity $4(F+M)/n^2$ has cut value $(F+M)y$. By definition $f-(F+M)y\le M$. For the other side, f is concave as a function of y since

$$f=1-2^{1-k}\sum_{i=0}^{\lfloor k/2\rfloor}\binom{k}{2i}(1-y)^i.$$

Thus $f\ge Fy$ and the opposite error is at most M. Let n tend to infinity with k fixed. The maximization over a continuum gives an upper bound. No assertion of equality for fixed k is made.

## 3. Sharp large-k expansion

**Theorem 2.** $k(1-m_k)-8\ln(k/8)\to8$.

For large k take an even r nearest $k/\ln(k/8)$. Then $k/r=\ln(k/8)+o(1)$. More generally, whenever $kx=\ln(k/8)+o(1)$, we have $(1-x)^k=(8+o(1))/k$, $x^k=o(1/k)$ and $y=4x+o(1/k)$. Expanding the quotient gives

$$g(x)=1-\frac{8}{k}\big[\ln(k/8)+1\big]+o(1/k).$$

This proves the required expansion at the grid point. Let $x_k$ maximize g. Its value tends to one by the grid bound, forcing $x_k\to0$ and $f(x_k)\to1$. Both endpoints give zero, so the stationary equation is

$$ k[(1-x_k)^{k-1}-x_k^{k-1}](1+y(x_k))=4(1-2x_k)(F+f(x_k)).$$

Consequently $k(1-x_k)^{k-1}\to8$. Taking logs first yields $x_k=O(\ln k/k)$, then $kx_k=\ln(k/8)+o(1)$. The same expansion applies and squeezes the infimum. The order of limits matters: we allow arbitrarily large finite terminal sets at each k.

| k | even r used | lower, rounded down | upper, rounded up |
|---:|---:|---:|---:|
|4|8|0.021399|0.021447|
|8|10|0.156136|0.156551|
|16|12|0.341556|0.341670|
|32|18|0.520351|0.520355|
|64|28|0.672120|0.672196|

The derivative numerator in y is $(1+y)f_y-f-F$, strictly decreasing inside the interval for $k\ge4$. This justifies one-dimensional root finding. The separate audit envelopes the maximum using rational tangents in y for k from 4 through 100. The leading asymptotic is a poor finite-size estimator at small k.

## 4. Two exact network families

Let $a=k-1$, $b=\lfloor k^2/4\rfloor$, $d_k=(b-a)/(b+a)$. For one k-edge the multiflow bound on a balanced cut gives $D\ge d_k$ and the clique of edge weight $2/(a+b)$ attains it.

**Transversal family.** Suppose the terminals have k colors and every k-edge meets each color once. With total k-edge weight W the exact error is $W d_k$, even with additional arbitrary nonnegative two- and three-edge resources. Approximate the k-edges separately. Two-edges are exact wires and three-edges are exact half-weight triangles. For the reverse bound merge by color. The k-edges give the constant W on nontrivial cuts. The extra terminal graph saturates the averaged multiflow inequality by pair counting, so its terms cancel. This proof permits shared terminals.

**Overlapping family.** Take all k-edges of $k+1$ vertices with weight one each. Put $B=\lfloor(k+1)^2/4\rfloor$. For $k\ge4$ the joint error is

$$t=\frac{k(B-k-1)}{B+k}.$$

Singletons have target k, other nontrivial cuts up to complement have target $k+1$. The multiflow inequality gives $k+1+t\ge (B/k)(k-t)$. The clique of weight $(2k+1)/(B+k)$ attains both endpoint errors. Its size-two cut rises above the singleton cut by at least one since $(k-2)(2k+1)\ge B+k$. Larger cuts up to half size increase monotonically. For five four-party resources, this gives $2/5$ versus the separate-error sum $5/7$. Dividing both by five restores unit total weight. The latter comparison is with the sum of individual optimum errors, not a lower bound on every algorithm based on cliques.

## 5. Scope and open problems

Do auxiliary vertices improve the limiting complete profile beyond the clique construction? A sufficient step for equality would be $\mathbb E b(U_x)\le4x(1-x)\mathbb E b(U_{1/2})$ for every undirected terminal graph and independent Bernoulli subsets. The proof above establishes the needed comparison at reciprocal even integers. We leave the continuum extension open here. Even an exact entropy fit does not determine a unique bulk or the quantum state. The hardware observations in the companion note do not test the large-k theorem.

## References

1. [Hayden, Headrick & Maloney, Holographic mutual information is monogamous](https://arxiv.org/abs/1107.2940).
2. [Bao et al., The Holographic Entropy Cone](https://arxiv.org/abs/1505.07839).
3. [Cui et al., Bit Threads and Holographic Monogamy](https://arxiv.org/abs/1808.05234).
4. [Bao et al., A Gap Between the Hypergraph and Stabilizer Entropy Cones](https://arxiv.org/abs/2006.16292).
5. [Czech & Shuai, Holographic Cone of Average Entropies](https://arxiv.org/abs/2112.00763).
6. [Fadel & Hernández-Cuenca, The Symmetrized Holographic Entropy Cone](https://arxiv.org/abs/2112.03862).
7. [Veldt, Benson & Kleinberg, Hypergraph Cuts with General Splitting Functions](https://arxiv.org/abs/2001.02817).
8. [Benson, Kleinberg & Veldt, Augmented Sparsifiers for Generalized Hypergraph Cuts](https://arxiv.org/abs/2007.08075).
9. [OpenAI, Arithmetic tensor geometry, Appendix A, research manuscript](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf).
