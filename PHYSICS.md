# Which physics could distinguish the models?

[中文](PHYSICS.zh-CN.md) · [Working paper](PAPER.md)

## 1. A test with identical computational-basis statistics

Use the normalized four-register code state $q^{-1}\sum_{x,y}|x,y,x,y+t x\rangle_{ABCD}$ over integers modulo $q=p^r$. This is the Choi state of controlled addition with multiplier t. Its ideal three-party information is $-\log_2(q/\gcd(t,q))$ by counting distinct shifts. This is closely related to established SUM-gate operator entanglement [Wang et al.](https://arxiv.org/abs/quant-ph/0210156), [Daboul et al.](https://arxiv.org/abs/quant-ph/0211185). An ideal divisibility staircase alone would not establish new physics.

Now apply a **classical mixture** of shift U followed by phase V on D, independent of the inputs. The basis action is $|d\rangle\mapsto e^{2\pi iV(d+U)/q}|d+U\rangle$. We deliberately retain D and discard C. Put $g=\gcd(t,q)$ and $J=I_3(A:B:D)$. Then

$$-J=\log_2(q/g)-H(U\mid V,U\bmod g).$$

**Derivation.** After tracing out C, A carries a uniform classical X. Conditioned on X the BD state is diagonal in the generalized Bell basis with labels $(tX+U,V)$. B and D separately reveal nothing about X. Thus $-J=I(X:BD)=H(tX+U,V)-H(U,V)$. The random shift $tX$ uniformly fills the subgroup of multiples of g, proving the formula. Computational readout alone gives $\log_2(q/g)-H(U\mid U\bmod g)$. The missing information is $I(U:V\mid U\bmod g)$. For $t=p^j$ the decrease of $-J$ from j to j+1 equals $\log_2 p-H(U_j\mid V,U\bmod p^j)$, where $U_j$ is the next base-p digit from the low end. The noise law must be held fixed. A scan resolves conditional digit entropies, not the full channel.

**Matched example.** Set q=4, t=2. Mix identity and shift by two equally. In arm II only, attach phase label two to that same shift. All computational-basis probabilities agree. The ideal J values are 0 and −1 bit. Both J values obey holographic monogamy, so the three-party graph distance is zero for both. This test probes hidden error structure, not violation of a holographic inequality.

**Protocol.** Sample x uniformly, prepare a maximally entangled BD pair of four-level systems and apply the controlled shift with that classical x. Flip a fair hidden coin for the error and retain the coin only for audit. Randomly interleave arms. In one readout measure both registers in the standard basis. In the other subtract B from D modulo four, then inverse Fourier transform B and measure both. Estimate mutual information between x and the joint labels without feeding the coin to the estimator. Verify the predicted Bell diagonality on a tomography subset and check calibration, leakage, coherent over-rotation and drift. An observed label contrast alone does not verify the noise model. A purely classical simulator can reproduce the labels if the apparatus is untrusted. No hardware execution of this proposal has occurred. The supplied four-qubit Pauli circuits test only the simpler ideal qubit step.

**What could change the field?** Extend the identity to coherent memory channels with rigorous witness bounds under incomplete measurements, or prove a resource separation that ordinary Schmidt data cannot see. At present the calculation follows from elementary finite-group information theory. Arithmetic tensor geometry [paper ref. 9](PAPER.md) motivated the choice of codes. It is not necessary for this identity.

## 2. What the archived hardware does test

For any three-party state purify to four terminals. Write $J=S_A+S_B+S_C+S_{ABC}-S_{AB}-S_{AC}-S_{BC}$. Its uniform distance from undirected graph entropies is $[J]_+/7$. Graphs have $J\le0$ [paper refs. 1–2](PAPER.md). Move the four singleton coordinates down and three pair coordinates up by $t=[J]_+/7$. Pair mutual informations decrease by $3t$ but remain nonnegative by strong subadditivity and purification symmetry. The new vector is realized by edges of half the new mutual informations and a four-arm star with arm weight $-J'/2$, where $J'=J-7t$. Seven coordinates imply the matching lower bound. This is a short corollary of known cone structure.

Use any fourth distinct measured qubit D as a helper for ABC. For local projective measurements with binary outcomes write $p=\Pr(A=1)$, $e_j=\Pr(A\ne j)$, h for binary entropy. Then

$$J\ge h(p)-h(e_B)-h(e_C)-h(e_D).$$

Indeed $J=I(A:B)-S(A|C)+S(A|BC)$ and $S(A|BC)\ge-S(A|D)$ by weak monotonicity. Local measurements lower bound the first mutual information. For j=C,D, measuring j and then dephasing A increases conditional entropy, which after measurement is bounded above by the entropy of the mismatch bit. The resulting bound also holds for local binary POVMs after subtracting $2\log_2\max_a\operatorname{Tr}M_a$ for the center measurement. Apply relative entropy data processing to $\rho_{Aj}$ and $I_A\otimes\rho_j$ to bound each conditional entropy by the classical one plus this single log term. This does not allow arbitrary correlated detector errors.

**Sharpness check.** Give the four-bit strings 0000 and 1111 amplitude $\sqrt{(1-\delta)/2}$ each and the six weight-two strings amplitude $i\sqrt{\delta/6}$ each. Pair spectra are $((1-e)/2,(1-e)/2,e,0)$ with $e=2\delta/3$. The lower bound misses J by exactly $2\delta$, so the leading small-error logarithm is tight. The fully dephased GHZ mixture has J=1 without entanglement.

**Table-only check.** For population P of the two uniform strings and absolute coherence $C=2|\rho_{0^n,1^n}|$, positivity lower bounds each output probability by $u=(P-\sqrt{P^2-C^2})/2$. Averaging the three choices of center in ABC bounds the sum of three mismatch rates by $2(1-P)$ on average by counting split pairs on ABCD. Concavity yields $J\ge h(u)-3h(\min(1/2,2(1-P)/3))$. Averaging over all triples replaces 2/3 by $\lfloor n^2/4\rfloor/\binom n2$. The four-ion values from [Monz et al., Table I](https://arxiv.org/abs/1009.6126) give 0.57265 bits at the reported central values. This is a summary-data sensitivity check.

## 3. Statistics and limits

Three retrospective [Zenodo](https://doi.org/10.5281/zenodo.23340620) records with complete population/coherence histograms were selected from the first available archive entries. The full release contains 24 sessions. See [Hernández et al.](https://arxiv.org/abs/2611.14114) and [archive details](DATA.md). Torino is archived but outside the source paper's main comparison. The 15 blocks contain 17,238 Z shots, 283,825 shots across settings. Each block gets tail budget $a=0.025/15$ for geometry and separately a for GHZ fidelity. Each one-sided Clopper–Pearson tail uses $a/(2n+\binom n2)$ for the n two-sided marginals and all pair upper limits. Minimize h on each marginal interval and maximize on each mismatch interval. Simultaneous coverage allows choosing the best center and helper. Fidelity uses half the sum of the Z agreement probability and alternating equatorial parities averaged over n settings. Weighted Hoeffding subtracts

$$\sqrt{\ln(1/a)(1/(4m_Z)+\sum_j 1/(n^2m_j))/2},$$

where m denotes shot counts. The nominal 95% joint guarantee requires a fixed analysis family, independent stable shots and correct settings. It does not control broader retrospective selection or device drift.

Of 9,080 overlapping triples, 187 have a positive lower bound. Two Miami 12-qubit records have bounds 0.11785 and 0.15631 bits for the same triple (zero-based string positions 1,0,2 with helper 3). Their global fidelity lower limits exceed 0.68. Calibration snapshots inserted into the local POVM penalty leave about 0.0455 and 0.0840 bits, taking the worse of both string orders. These are sensitivity estimates, not calibrated confidence intervals. The marginal Torino signal disappears. Positive J alone is compatible with classical shared randomness. A whole-register fidelity witness cannot assign causation to this local signal.

## 4. Longer-range bets

- Test whether restricted real or tree placements can identify code states up to equivalence. A null space containing distinct realizable profiles would refute unique reconstruction. Compare [p-adic AdS/CFT](https://arxiv.org/abs/1605.01061) and [arithmetic tensor networks](https://arxiv.org/abs/1605.07639). An auxiliary valuation is not a spacetime coordinate.
- Search for states with the same cut spectra but distinct conversion rates under explicitly bounded rational local maps. A physical claim requires a noise and success-probability model. Unrestricted local unitaries may erase the distinction.
- In scattering amplitudes test independent bases of multiple zeta values on known low-order coefficients before pursuing higher orders. [Elliptic one-loop contributions](https://arxiv.org/abs/1412.5535) already caution against an ordinary-zeta-only ansatz. No new particle or coupling follows from arithmetic independence alone.
