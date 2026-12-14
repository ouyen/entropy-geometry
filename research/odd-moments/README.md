# Odd moments on zero-sum triples · 零和三元组上的奇矩

[English proof](paper.pdf) · [中文导读与归纳检查](Chinese.pdf) · [Source](paper.tex) · [AI review of the main induction](internal-review.md)

For the restriction to r zero-sum triples the first relation has weight (3r+1)(3r+2)/2 for all r ≥ 3 and spans a line. For r=1,2 the weights are 10,25. For r ≥ 4 the nullities starting at the first relation are 1,0,1,1,2,2,4,4,7 through offset eight. The proof for arbitrary multiplicity is in Sections 2–4. The extra interval is a separate computer-assisted result in Sections 5–6. The column count is formal on a complex MHV locus. See [prior amplitude reduction](../string-rank/supplement.pdf) and [earlier finite certificates](../review14/proof.pdf).

## Recompute

Use Python 3.12 with assertions enabled, from this directory. Only the optional last step needs python-flint 0.9.0.

    python pairs12.py
    python two.py
    python verify.py --core
    python verify.py | diff - verification.txt

The main threshold proof uses the 12 by 12 interpolation determinant in pairs12.py. The five-point exception uses the expansion in two.py. The two alternative evaluation matrices in verify.py are independent checks on the 9-letter base. For the extra eight weights the 12-letter tests require the full run with python-flint. The finite loop over r in the script checks edge cases only. The proof for unbounded r is the exchange argument. The internal review preceded the eight-weight extension. No external peer review or priority determination.

Build paper.tex twice with pdflatex. The Chinese edition uses Pandoc, Playwright, Chromium and CJK fonts via render.py.
