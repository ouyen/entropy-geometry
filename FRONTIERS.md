# Beyond quantum information: what can new arithmetic change in physics?

**Research map · 13 December 2026** · [中文](FRONTIERS.zh-CN.md)

## What is new, and what is independently established?

The [12 December release](https://github.com/openai/math/blob/main/history.md) contains distinct claims. [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) addresses simultaneous approximation and tensor costs. [The odd-zeta manuscript](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf) claims independence of π and odd zeta values and a numerical Hoffman basis for multiple zeta values (MZVs). [The periods manuscript](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf) concerns algebraic relations for specific geometric periods over number fields. Treat these as research claims pending expert checks. Our targeted arXiv search found no verified independent physics application of these December manuscripts. Indexing lags and incomplete coverage matter. None of the examples below is credited with using them.

## A calculation that separates two notions of independence

In the conventions of [D’Hoker & Green, Eq. 2.3](https://arxiv.org/abs/1906.01652), strip the massless pole from the **tree-level flat-space type II four-graviton scalar factor**. With dimensionless variables summing to zero,

$$V=\exp\left(2\sum_{j\ge3,\ j\text{ odd}}\frac{\zeta(j)}j P_j\right),\quad P_j=s^j+t^j+u^j.$$

Let $a=P_2/2$, $b=stu$. Newton recurrence gives $P_j=aP_{j-2}+bP_{j-3}$ for $j\ge3$, starting from $3,0,2a$. At homogeneous weight n regard each odd-zeta monomial as a formal label. Its coefficient is a polynomial in a and b. The rank over the rationals of this list of polynomials is exactly the number of integers L with $1\le L\le n/3$ and $L\equiv n\pmod 2$ for $n\ge3$.

**Proof.** Each odd $P_j$ begins in increasing powers of b with $j a^{(j-3)/2} b$ by the recurrence. A product of L such terms starts at $b^L$ with a nonzero coefficient. Each admissible L occurs by taking L−1 threes and the remaining odd part. The distinct lowest powers give a triangular independent family. Homogeneity allows only $a^{(n-3L)/2}b^L$ with those L, proving the upper bound. This is an elementary consequence of the existing amplitude formula. No new scattering amplitude is claimed.

| weight | formal monomials | rank | nullity |
|---:|---:|---:|---:|
| 10 | 2 | 1 | 1 |
| 12 | 3 | 2 | 1 |
| 20 | 10 | 3 | 7 |
| 30 | 40 | 5 | 35 |
| 40 | 131 | 6 | 125 |

At weight ten the contribution is $a^2 b^2(4\zeta(3)\zeta(7)+2\zeta(5)^2)$. Changing the angle at this order cannot independently fit both coefficients. If the odd-zeta claim holds, the **numerical coefficients** of the distinct allowed powers of a and b are linearly independent over the algebraic numbers, since the coefficient matrix has full row rank and its zeta monomials are independent. This conclusion concerns exact relations. It does not imply independence of experimental observables with arbitrary real coefficients. The rank is unconditional. See [exact computation](gravitons.py) and [table](graviton-ranks.csv). The Hoffman column counts the ambient MZV space under the manuscript's claim, not the amplitude.

**Best next test.** Use tree-level five-graviton kinematics at weight ten. Fix the same normalization, subtract known factorization poles, impose momentum conservation, crossing and on-shell tensor relations, and retain independent polarizations. Project onto the two odd-product labels in a declared basis including all other periods. A nonzero two-by-two minor at exact generic points proves that the two columns separate. To prove rank one requires an identity modulo the kinematic relations. This has not been computed here. A symbolic precedent to check first is [Schlotterer & Stieberger](https://arxiv.org/abs/1205.1516).

## Who is doing what?

1. **Scattering amplitudes.** [Dixon and Dulat, 10 December](https://arxiv.org/abs/2612.16365) obtain the planar seven-loop six-gluon NMHV amplitude in maximally supersymmetric Yang–Mills theory with weight-11 triple coproducts and boundary data. [Song He](https://arxiv.org/abs/2611.08878) studies a three-loop form factor beyond the planar limit. Audit MZV boundary constants for redundant parameters first. A basis theorem will neither select the function alphabet nor calculate the integrals.
2. **Strings and AdS.** [Alday, Hansen and Silva](https://arxiv.org/abs/2209.06223) use single-valued periods for AdS amplitudes. [Nocchi et al.](https://arxiv.org/abs/2606.09769) study all-multiplicity worldsheet building blocks. [Claasen and Doroudiani](https://arxiv.org/abs/2602.19979) report MZVs, logarithmic zeta derivatives and an unidentified constant at five points and one loop. An ordinary MZV result does not classify the latter two. [Mohseni](https://arxiv.org/abs/2612.11903) studies recovering the type IIB axio-dilaton from two four-graviton couplings modulo symmetries. Parameter identifiability is a promising inverse problem.
3. **Classical gravity and gravitational waves.** [Vanhove, 3 December](https://arxiv.org/abs/2612.06116) reviews K3 and Calabi–Yau threefold periods in post-Minkowskian scattering. A viable problem is to specialize a maximal cut at a nonsingular algebraic kinematic point, verify the hypotheses on its period realization, then check whether a numerical cancellation survives in a gauge-invariant observable. Theorem transfer to a variable family, regularization and waveform accuracy all require additional work.
4. **Black hole microstates.** [Pioline and Raj](https://arxiv.org/abs/2507.08551) study BPS counting, generalized error functions and mock modular completions. Try a fixed-charge benchmark and check wall crossing. The arithmetic connection is more indirect. No quantitative improvement to astrophysical entropy follows.
5. **A different AI result.** [Nathaniel Craig](https://arxiv.org/abs/2610.09093) with [GPT assistance](https://openai.com/index/step-toward-defining-the-standard-model/) proposes a gauge-invariant measure for lattice chiral fermions. A robust nonperturbative definition of chiral gauge theory would matter greatly. This work predates the new arithmetic manuscripts.

**What would qualify as a breakthrough?** A new independently verified amplitude coefficient, a selection rule forcing the absence of a period across a family of physical observables, or a provable reduction that changes a previously inaccessible calculation. None is established by this survey.
