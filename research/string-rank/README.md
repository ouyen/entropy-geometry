# Exchange channels and selective zeros in five-graviton string scattering

**Research draft, 13 December 2026.** Read Chinese.pdf for a Chinese overview, paper.pdf for the theory and supplement.pdf for two independent companion notes. No external referee review. No experimental detection of a string effect. Targeted searches recorded in review-search.txt are limited and cannot establish novelty.

中文阅读顺序建议为 Chinese.pdf、paper.pdf 公式（1）和（4）、supplement.pdf 附录 A。三喷注检验的对象是束流对称性。附录 B 讨论复动量切片，不能将给出的秩视为一般实散射的秩。

## Reproduce

Use a fresh directory, Python 3.11+ with the pinned packages, and run from the directory containing this file. Do not use optimized Python (-O), which disables assertions. The .log files record observed results. Numerical residuals depend on precision and platform.

    python -m pip install -r requirements.txt
    python real_family.py
    python channels.py
    python poles.py
    python figures.py

These run without any data download after dependencies are installed. The first checks the polynomial family and reconstructs four-momenta on a grid. The second compares the two Selberg eigenvalues against ordered hypergeometric functions and tests their closed factors via the sine kernel. The third checks pole order by a ratio test on the derived expressions. The fourth uses the compressed event table, independently recomputes T,U and both figures, and prints binomial statistics.

    bash fetch.sh
    python selection.py raw/boo.tar
    python crosscheck.py raw/boo.tar raw/aux.tar

The two source archives are from arXiv:1304.7918v3 and arXiv:1307.3534v2. The scripts pin the relevant members by SHA-256. The Mathematica notebook is read as text, never executed. Crosscheck prints the number of nonzero monomials in each difference. Both sources may share calculations. Agreement does not certify independent derivation.

    python certificates.py
    python determinant.py
    g++ -std=c++17 -O3 independent.cpp -o rankcheck
    ./rankcheck
    python klt.py

Companion B. The rank bounds combine finite field lower certificates and rational identities. In ranks.csv prime_1 and prime_2 are ranks modulo 1000000007 and 1000000009. C++ uses a separate recurrence and prime 65521. The relation files give multipliers before and after the moment columns acquire the exponential prefactors. klt.py checks a complex five-point approach to the split locus.

## Optional raw CMS rerun

    bash fetch.sh cms
    python cms.py raw
    python figures.py

This downloads about 744 MB of NanoAOD files and the certified lumisection list as well as the two theory source archives. Adler-32 checks in cms.py cover every collider input. Data courtesy of CMS, CERN Open Data Portal records 30525, 30558 and 14220. See supplement.pdf for citations and selections. Raw files are excluded. events.csv.gz is a derived table of selected events with columns run, lumi, event, five cyclic invariants in beam and descending jet-pT order (normalized to a=1), T and U. No weights or efficiency corrections. Rerunning cms.py replaces the table.

## Documents

Use pdflatex twice on paper.tex and supplement.tex. For Chinese.pdf, use pandoc, Chromium at /usr/bin/chromium, Noto CJK fonts and Python Playwright. Run pdftocairo -svg nodes.pdf nodes.svg and similarly for jets, then python render.py. All documents are working drafts prepared with AI assistance.
