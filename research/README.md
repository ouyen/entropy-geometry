# Amplitudes and gravity · 振幅与引力研究

**14 December 2026 · Research drafts · 研究预稿**

Start with [the all-multiplicity proof](odd-moments/paper.pdf) or [中文导读](odd-moments/Chinese.pdf). We determine the first dependence of formal products of odd moments on a complex split. At n external legs the weight is (3n−8)(3n−7)/2 for n ≥ 6. At four and five legs the answers are 10 and 25. The proof uses polynomial divisibility and one 12 by 12 determinant for the general induction. Computer-assisted extensions are identified separately.

**阅读提示。** 最新定理解决了特殊复动量构型上的首关系问题。一般实散射、完整多点因子化和实验验证仍各有独立的难点。较早文稿按当时进度保留，若记录为开放问题，可对照后续目录。所有文稿均由 AI 辅助完成，内部复核不等同于外部同行评议。

## Results and evidence

| Study | 中文 | English | Scope |
|---|---|---|---|
| [Odd moments](odd-moments/) | [任意点数首关系](odd-moments/Chinese.pdf) | [Proof](odd-moments/paper.pdf) | First kernel and eight subsequent weights under stated conditions |
| [Previous review](review14/) | [七点与留数界](review14/Chinese.pdf) | [Proof](review14/proof.pdf) | Finite cases and independent split residues |
| [Five gravitons](string-rank/) | [交换通道](string-rank/Chinese.pdf) | [Paper](string-rank/paper.pdf) · [Supplement](string-rank/supplement.pdf) | KLT, formal rank, exploratory CMS symmetry test |
| [Forward limit](forward/) | [谱权重与黑洞](forward/Chinese.pdf) | [Note](forward/note.pdf) | GW150914 and GW250114 summaries, no strain refit |
| [Scalar](scalar/) | [自旋四重数](scalar/Chinese.pdf) | [Paper](scalar/paper.pdf) | Conditional selection, 200-level projected tests |
| [Compton](mixed/) | [混合散射](mixed/Chinese.pdf) | [Paper](mixed/paper.pdf) | A specified interpolation and Regge hypothesis |
| [Satellite](lambda/) | [形变正性](lambda/Chinese.pdf) | [Paper](lambda/paper.pdf) | Four-dimensional four-point tests |
| [Factorization](sixpoint/) | [高点因子化](sixpoint/Chinese.pdf) | [Paper](sixpoint/paper.pdf) | Obstruction for a specific prescription |
| [Positivity](all-levels/) | [周期谱全层证明](all-levels/Chinese.pdf) | [Paper](all-levels/paper.pdf) | Periodic four-point product |
| [Spectrum](reciprocity/) | [谱刚性](reciprocity/Chinese.pdf) | [Note](reciprocity/note.pdf) | Conditional reflection argument |
| [Crossing](constraints/) | [交叉与简并](constraints/Chinese.pdf) | [Paper](constraints/paper.pdf) | Growth and allowed states |
| [Dispersion](dispersion/) | [共振强度](dispersion/Chinese.pdf) | [Paper](dispersion/paper.pdf) | Bounds on spin and spectral weights |
| [Trajectory](trajectory/) | [自旋界](trajectory/Chinese.pdf) | [Paper](trajectory/paper.pdf) | Spectral reflection |
| [Earlier geometry study](geometry/) | [测量与几何](geometry/report.pdf) | [GHZ paper](../PAPER.md) | See the repository root for hardware data and code |

The satellite, its candidate mixed amplitudes, and the formal split moments have different assumptions. The restriction theorem does not establish a new gravity theory. The arithmetic-independence application in the forward note is conditional. No manuscript has been submitted to a journal by the assistant.

## Reproducibility

Follow the README within each study. Numerical inputs from other authors for ringdown are fetched from their original sites with hash checks. The CMS derived event table tests beam symmetry. The original GHZ release remains available at tag v0.1.0. Run the tests in a working copy because some scripts regenerate tracked artifacts. Verify the snapshot from the repository root using the following command before running generators.

    sha256sum -c research/SHA256SUMS
