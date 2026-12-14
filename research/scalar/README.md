# A spin-four multiplicity test for deformed gravitational scattering

Start with Chinese.pdf for the three-page overview or paper.pdf for the nine-page technical note. Reviews.pdf collects five internal AI reviews. The latest interpolation argument and cutoff were checked separately in follow-up. The two preceding notes are in previous/. The tests apply to specified projections. No general uniqueness or consistent nonzero quantum gravity theory is claimed.

## Reproduce
Run from this folder with Python, python-flint 0.9.0 and sympy 1.14.0. Keep assertions enabled. The full run may take several minutes. Exact fractions can become large.

    python audit.py
    python check.py 200 > scalar-new.txt
    python transition.py 2 200 > transition-new.txt
    diff results.txt scalar-new.txt
    diff transition.txt transition-new.txt
    python reviews/r7-six.py

The audit checks the printed coefficient table against the rational reconstruction, polynomial identities, and saved log coverage. To recompute all partial waves use the next two commands. The scalar log begins with the coefficient vector including a unit weight for the fixed boundary polynomial. Each subsequent line gives mass level, channel, number of spins including zeros and number strictly above the bound. The transition log gives level and two maximum budget ratios displayed as floats only after exact assertions. Repeated rational projection and the reference SymPy triangular decomposition are independent methods. The saved transition run preceded the addition of a redundant closed-form A_n assertion, tested separately at low levels.

In exact.py, the Jacobi projection uses the moment of ((z-1)/2)^j in degree i divided by the common scale to power i. Starting at j=i with 1/binom(2i+a+b,i), successive moments have ratio -(j+1)(a+j+1)/[(j+1-i)(a+b+j+i+2)] before scaling. The symmetric routine uses z^j, advances by two and removes the formal threshold power. These recursions follow by Rodrigues and beta integration. Thus gram() stores G divided by n^j, absorbing the n^j in the analytic bound.

The optional scan in exact.py uses scipy and numpy and overwrites sol.txt. Only run it in a scratch copy. The supplied sol.txt is a search seed. check.py rounds the free entries, solves the remaining equalities over the rationals and performs exact polynomial division. The paper table is the exact candidate. The scalar and transition witnesses have been tested separately against their stated bounds. Unspecified amplitudes are not set to zero by default.

Rebuild the English PDF with pdflatex twice. The Chinese and review renderers use pandoc, Playwright, Chromium and CJK fonts.
