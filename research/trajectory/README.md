# Spin bounds and spectral reflection

先读 Chinese.pdf。英文稿第 1 至 2 节给出逐态自旋界，第 3 至 4 节给出谱反射与有限缺线定理，第 5 节讨论单参数形变。Reviews.pdf 为五组 AI 多轮内部核查，含较早的探索。background 中为同一研究的前期文稿。

Use Python 3 to run python verify.py 200 for the integer endpoint calculation. The first level is analytic. Use python independent.py with SymPy for the independent low-level check. The exact integer computation tests a finite truncation only. Run pdflatex twice on paper.tex. The render scripts use Pandoc, Python Playwright, Chromium and Noto CJK.
