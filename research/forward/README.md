# Spectral moments and ringdown

Chinese.pdf is the reader overview. note.pdf contains the derivation and limitations. This is an exploratory calculation, with no independent peer review and no claim of a new observational bound. It does not require the conditional scattering selection argument of the prior paper.

## Run

Use Python 3 with numpy, scipy, qnm and mpmath. Tested with numpy 2.3.5, qnm 0.4.4, mpmath 1.3.0. Execute in this folder with assertions on.

    python fetch_data.py
    python moments.py
    python project.py
    python grid.py
    python refit.py

moments.py checks the subtracted gamma product at 12 points against the digamma and moment forms. project.py writes prediction.csv. Frequencies are in Hz, masses in solar units before conversion and the illustrative effective length is 20 km. Derivatives use centered spin steps of 0.0001 and 0.00005. grid.py repeats the projection on tabulated grids. refit.py solves the two real nonlinear Kerr equations and compares the overtone derivative to the matrix expression. Both import project and rewrite its CSV. Results are saved in the matching text files. Spin offsets of 0.01 are sensitivity checks, not credible intervals. Branches are separate scenarios.

## Source data

- GW150914-v3 from https://gwosc.org/eventapi/json/GWTC-1-confident/GW150914/v3/ (GWOSC, LIGO Scientific Collaboration and Virgo Collaboration, https://doi.org/10.7935/82H3-HH23). Source mass, redshift and preferred final spin from the JSON. This research uses data from the Gravitational Wave Open Science Center, a service of LIGO Laboratory, the LIGO Scientific Collaboration and the Virgo Collaboration.
- GW250114 medians manually transcribed from Table I, NRSur7dq4 column, https://arxiv.org/abs/2509.08054 . Mass 62.7, detector-frame mass 68.1, spin 0.68. The comparison uses the reported two-mode logarithmic deviation in the main text at six mass times. These summaries have correlated uncertainties. No strain likelihood or posterior sampling is performed.
- Sixteen data tables from P. A. Cano et al., https://arxiv.org/abs/2409.04517 and https://github.com/pacmn91/BeyondKerrQNM/tree/0afe6281bec6a6224bfd55fe4600d5966c6a7135 . Files with domega in the name come from QNM_shifts, others from Fits. Git blob digests were checked. Only modes 220 and 221, operators 1 and 2, plus and minus branches are used. The grid check compares two representations of the same theoretical input. Kerr frequencies are from Leo C. Stein's qnm package, https://doi.org/10.21105/joss.01683 .
- Arithmetic input, conditional only, https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf . See note.pdf for scattering references and action conventions.

The English paper builds with pdflatex. The Chinese renderer uses pandoc, Playwright and Chromium with CJK fonts.
