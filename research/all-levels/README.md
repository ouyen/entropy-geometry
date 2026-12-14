# All-level positivity for a periodic four-point product

AI-assisted working draft, 14 December 2026. No external referee report. Read Chinese.pdf for the overview and review, paper.pdf for definitions and proof. This package supersedes the previous finite-level evidence for the parameter interval [2,4]. Its physical scope is tree-level massive-pole residue positivity, including the specified four-graviton ansatz. It does not establish a local UV completion or an experimental discovery.

## Reproduction

Use Python 3.11 or later without -O. All scripts use exact arithmetic. Only bounds.py is needed for the finite checks in the proof. No input from the previous 80-level scan is used.

    python bounds.py
    python second_check.py
    python -m pip install sympy==1.14.0
    python audit.py
    python helicity.py

- bounds.py computes the recurrence for Eq. (7), the small-k bound by cross multiplication, and Eq. (8). margins.csv is regenerated.
- second_check.py uses a separate direct integral implementation, the central-factorial weights before simplification and quadratic minimization for all real n >= 32 at small k. It shares no code with bounds.py.
- audit.py checks the scale-dependent contour coefficient against direct polynomial angular integration. It also checks the Newton identity in two variables at fixed degrees.
- helicity.py compares angular projections of the Wigner functions against Clebsch products using symbolic arithmetic.
- checks.log gives reference output. prior-search.txt and inspire.txt record selected searches and citing titles, not an exhaustive review. Included article identifiers are arXiv IDs. No one else has certified the proof or priority.

To rebuild, run pdflatex twice on paper.tex. The Chinese edition uses render.py with pandoc, Playwright, Chromium at /usr/bin/chromium and Noto CJK fonts.
