# From high-spin tails to the closed-string spectrum

中文导读见 Chinese.pdf，完整条件、证明、已有工作和未决问题见 note.pdf。内部研究草稿，未经过外部审稿。没有使用实验数据。

An AI-assisted theory note for independent checking. No empirical validation or all-level positivity claim. Read note.pdf pp. 1–5 for hypotheses and proofs, pp. 6–8 for arithmetic and interval examples and p. 9 for checks and references.

## Reproduction

Use Python 3.11 or later without -O. The interval and fixed-block checks use only the standard library. Run in a fresh copy to retain original tables.

    python interval.py
    python block.py
    python -m pip install sympy==1.14.0 mpmath==1.3.0 matplotlib==3.10.8
    python test.py
    python plot.py

interval.py generates interval.csv with exact integer arithmetic. Check for 80 rows and zero nonpositive coefficients. block.py generates blocks.csv at H=q/d, with M=d times the squared mass. The last failed test for H=5 at M=5 is the expected negative control. test.py checks finite spectra, periodic combinatorics, an arithmetic transformation and truncated partial waves via Legendre Q. Only the spin decay plot uses these numerical estimates. The certificate concerns scalar partial-wave positivity, not full unitarity.

For typesetting use pdflatex note.tex twice. For the Chinese edition use pdftocairo -svg tails.pdf tails.svg then python render.py with Pandoc, Playwright, Noto CJK fonts and Chromium at /usr/bin/chromium. Source links appear in the PDFs. search.txt records a subset of arXiv API queries only, not a systematic priority review.
