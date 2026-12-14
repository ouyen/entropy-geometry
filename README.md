# Entropy geometry · 熵与几何

**New research · 2026-12-14**　[振幅与引力研究索引 / Research index](research/README.md) · [中文证明导读](research/odd-moments/Chinese.pdf) · [English proof](research/odd-moments/paper.pdf)

For a complex split of n-point tree amplitudes with n ≥ 6, the first linear dependence among formal odd-moment products occurs at weight (3n−8)(3n−7)/2. [Proof and reproducibility](research/odd-moments/). This result concerns a restricted kinematic map. The broader gravity proposal remains open.

## GHZ networks · GHZ 网络

**Bilingual working paper · 双语研究预稿 · v0.1**  
AI-assisted derivations, code and writing. No external peer review or confirmed priority. 由 AI 辅助推导、编程与写作，尚未外审或确认优先权。

| Read | 中文 | English |
|---|---|---|
| Main theorem | [GHZ 网络的最优图逼近](PAPER.zh-CN.md) | [Uniform approximation of GHZ profiles](PAPER.md) |
| Beyond quantum information | [弦论、胶子、黑洞和引力波](FRONTIERS.zh-CN.md) | [String theory, amplitudes and gravity](FRONTIERS.md) |
| Physical tests | [硬件复算、噪声反例](PHYSICS.zh-CN.md) | [Hardware and noise models](PHYSICS.md) |
| Internal review | [原创性与证据边界](REVIEW.md) | [Checks and limitations](REVIEW.md) |
| Print | [中文合订本](Chinese.pdf) | [English edition](English.pdf) |

**Question.** Can overlapping GHZ states be mistaken for one ordinary graph when all subsystem entropies are compared? The answer depends on the overlap pattern. For k-party resources with total weight one, the infimum over all finite networks of the best uniform graph error is

$$m_k=1-\frac{8}{k}[\ln(k/8)+1]+o(1/k).$$

**主要发现。** 任意多份 k 方 GHZ 态可以共享端点。即便选最有利的共享方式，随着 k 增长，一个无向最小割图在最差切分上的最小误差仍趋近每单位资源 1 比特。这个数学结论不依赖 OpenAI 新手稿的正确性，也没有在量子芯片上验证时空涌现。

[Bounds](bounds.csv) · [Hardware summaries](results.csv) · [Quantum noise predictions](noise.csv) · [Four-graviton ranks](graviton-ranks.csv)

## Reproduce / 复算

Python 3.12, with versions in requirements.txt. Run from the repository root, offline once dependencies are installed. No hardware job is submitted. 建议先校验，再执行复算。生成结果会覆盖同名表格。

~~~bash
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
bash reproduce.sh
~~~

- asymptotic.py and network.py compute finite brackets and test explicit construction costs. audit.py independently recomputes all triple lower bounds and uses rational tangent checks.
- noise.py verifies the shift/phase predictions by direct partial traces. gravitons.py performs rational polynomial elimination through weight 40.
- analyze.py, replicate.py and calibration.py export hardware and ion summaries. check.py and shear.py test ideal formulas. verify_circuits.py parses the 162 generated circuits and checks ideal tomography. [详细复现说明](REPRODUCE.zh-CN.md). See [validation log](validation.log).
- Measurement strings use zero-based positions from the left. ABCD lists center, two partners and helper. The helper does not enter the target triple. Ideal circuits and noise tables contain simulations only.
- PDF generation is optional and requires pandoc, Python Playwright, system Chromium and Noto CJK fonts. Run python publish.py.

## Data and attribution / 数据来源

Sergio Hernández López et al., [Cross-Platform Benchmarking Data](https://doi.org/10.5281/zenodo.23340620), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [associated paper](https://arxiv.org/abs/2611.14114). Three unchanged normalized IBM JSON files. DATA.md and schema.json are renamed copies from the archive. Derived tables are our reanalysis, without endorsement. The license of these sources does not automatically apply to other repository contents. Ion summaries transcribed from [Monz et al., Table I](https://arxiv.org/abs/1009.6126).
