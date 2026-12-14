# Four-, five- and six-point factorization study

Read Chinese.pdf for a three-page overview, paper.pdf for the five-point transfer identity and six-point tests, four-point/paper.pdf for the revised positivity theorem, Reviews.pdf for eight independent AI review notes from four agents. The original review Markdown is in reviews/. Reports address different stages. The four-point revision includes the convergence and parity clarifications requested. No outside human referee has certified the results.

All calculations are theoretical. The main exclusion needs a common sphere-generated lift, a meromorphic continuation of the specified germ and ordinary positive-norm channel factorization. There is no full H≠2 gravitational completion here, nor a no-go theorem for every possible gravitational theory. The six-point calculation is a necessary residue test, not an explicit six-leg UV amplitude.

## Checks

Use Python 3.11 or later with assertions enabled. The symbolic and numerical tests use SymPy 1.14 and mpmath 1.3. Plotting uses matplotlib, NumPy and SciPy.

    python verify.py
    python plot.py
    cd four-point
    python bounds.py
    python second_check.py
    python audit.py
    python helicity.py

In the root, verify.py checks the KLT weights and Gram determinant, compares Selberg values to the ray expression, evaluates the master equation and tests the pole limit. The quantity -K^2 in its output uses a stripped normalization only. Numerical samples do not substitute for the analytic identity. In four-point/ the finite rational certificate uses only bounds.py. The other three scripts are cross-checks with direct integral, projection and Clebsch calculations. Each folder includes a checks.log.

Use pdflatex twice on each paper.tex in its own folder. For Chinese PDFs, regenerate signal.svg with pdftocairo -svg signal.pdf signal.svg then run render.py and review_pdf.py with Pandoc, Playwright, Chromium and Noto CJK fonts installed. Review PDF typesetting normalizes legacy math font macros. The original text is included. See four-point/ for part of the literature search, and reviews/review-new-priority.md and reviews/review-priority.md for search limits and sources.
