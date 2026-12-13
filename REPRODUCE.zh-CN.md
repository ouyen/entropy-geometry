# 量子测量与几何拟合误差 · 复现说明

先读 PAPER.zh-CN.md 和 PHYSICS.zh-CN.md。当前是研究札记，未同行评审。没有向云硬件提交作业。

## 复算

Python 3 加 NumPy、SciPy、jsonschema 即可离线运行。测试版本见 requirements.txt。在本目录运行以下命令。分析脚本仅读取这三个 IBM JSON 和 schema，生成同名 CSV 文件。

```bash
export OPENBLAS_NUM_THREADS=1
python analyze.py
python replicate.py
python calibration.py
python check.py
python shear.py
python verify_circuits.py
```

- results.csv 每行保留一个规模的最佳三元组和辅助位。ABCD 从存档字符串左端起 0 编号，空格分隔。ones 为中心 A 的 1 次数，disagreements 按 AB、AC、AD 排列。I3_plugin_bound 是把点频率代入所得的下界估计，I3_lo 才使用同时区间。tv_radius 是令该组下界变为零所需的统一概率扩张半径，零表示本就无证书。原始 Z 分布若受更小总变差扰动，各事件变化不超过此半径。
- triples.csv 列出全部三元组，前三位无序，第一位作中心，末位作辅助。每行挑选最优中心及辅助，同分按遍历顺序处理。replicate.py 比较同规模的无序三元组，不要求相同辅助。calibration.csv 对 results.csv 已选组合做保守串序敏感性分析，未重新选优。
- ions.csv 手工录入 Monz 等 [arXiv:1009.6126](https://arxiv.org/abs/1009.6126) 表 I 的统计量，down_shift 是同时下移的标准差倍数。并非独立新采样。
- check.py、shear.py 验证推导和投影。circuits/ 内文件名前缀 0 为两对 Bell，1 为加跨对 CNOT。其余四字符表示 q[0],...,q[3] 的测量轴。verify_circuits.py 解析生成文件的门子集并以理想状态向量复算 162 个电路，用 Pauli 展开重建每臂密度矩阵。ideal_probabilities.csv 是理论模拟，第一字符为 q[0]，若后端返回 c[3]...c[0] 须反转。没有将模拟计入实验结果。
- validation.log 是本次运行的关键输出。校验归档文件可运行 sha256sum -c SHA256SUMS，建议在复算前检查。

## 数据归属与范围

Sergio Hernández López et al., [Cross-Platform Benchmarking Data](https://doi.org/10.5281/zenodo.23340620), 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。论文 [Hernández et al., Cross-Platform Benchmarking of GHZ-State Generation in Quantum Processors via Cloud Services](https://arxiv.org/abs/2611.14114)。保留三个 normalized_results JSON 的原始字节。DATA.md 与 schema.json 是源 README 及 schema 的改名副本，遵循相同许可。新增分析及导出表由本次研究生成，原作者未背书。

来源 https://zenodo.org/records/23340620/files/ghz-benchmarking.zip 。取压缩包前部可完整读取、含 population_coherence 测量计数的三个文件，以及目录尾部的说明和模式。未对其余数据做全样本断言。每个所用记录核实 ZIP 目录 CRC32，Miami 164826、Miami 170133、Torino 234422 依次为 144a57bc、71d60a0e、43a36525。未对整个远程压缩包作哈希验证。统计解释适用于所选 15 块的给定抽样设计，见报告第 5 页。
