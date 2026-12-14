# Internal review, 14 December 2026

Read Chinese.pdf (review and AI critique) and proof.pdf (new proof and bounds). The new results concern formal odd moments on the complex split only. This historical review preceded public release. No external review. The original drafts appear in ../string-rank/ for context.

## Exact checks

Python 3.12 with python-flint 0.9.0, sympy, numpy and mpmath. Run from the review directory with assertions enabled.

    python test.py
    python small.py
    python four.py
    python second.py
    python four_fresh.py
    python stair.py

test.py computes independent direct binomial and finite-field tests, checks the column conventions of both CSVs, constructs spinors, and checks Gamma residues. small.py and four.py implement the elementary generator matrices with modulus 1000003. second.py generates individual roots with a different deterministic sequence, uses power sums modulo 65521, checks the swap divisors and counts columns. four_fresh.py is a separate AI reviewer's implementation. stair.py evaluates the weight-91 determinant. The three chosen primes can be checked by trial division. Only the last two weights 18 and 19 at N=9, 24 and 25 at N=12, are needed. Evaluation of a nonzero minor is an exact lower bound, not an upper bound. The upper bound and uniqueness need the proof.

## Prior scripts and logs

The top-level logs are reruns. Inside ../string-rank/ see the previous README for the exact commands, including theory archive fetching. The derived CMS table was used, not the optional raw download. The older upper and lower rank tests used the supplied Python and C++ implementations. The additional six.log comes from the separate sixpoint/verify.py run. The previous GHZ project was run in a temporary copy using its reproduce.sh, with zero diff between fullghz.log and validation.log. GHZ source and experimental inputs remain in the original project. No new experimental sampling occurred.

## Search and build

search.py issues targeted INSPIRE queries, with results in literature.log. Zero counts are not a priority determination. The local review also compared arXiv source equations cited in the PDFs. Build proof.tex twice with pdflatex, and render.py with Pandoc, Playwright and Chromium for the Chinese edition. Original paper and supplement TeX inputs accompany the original PDFs.
