# 除了量子信息，新数论能改变哪些理论物理计算？

**研究地图 · 2026 年 12 月 13 日** · [English](FRONTIERS.md)

## 先区分三条数学结果

[OpenAI 12 月 12 日公告](https://github.com/openai/math/blob/main/history.md)中的[算术张量几何](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf)研究张量成本和多处逼近。[奇数 ζ 值手稿](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf)声称证明 π 与奇数 ζ 值的代数独立性，以及数值多重 ζ 值的 Hoffman 基底。[周期与单值群手稿](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf)讨论特定数域上代数几何周期的关系。本文对新手稿的使用均为条件性的。本次 arXiv 题录检索没有确认已独立应用这些 12 月新稿的物理论文。存在索引延迟和检索不全的可能。下面列的是有具体接点的相邻工作。

## 一个算例：数学常数独立，实验能分别看见吗？

按 [D’Hoker 与 Green 式 2.3](https://arxiv.org/abs/1906.01652) 的约定，考虑平直时空 II 型超弦四引力子树级振幅，剥去无质量极点后的标量因子。无量纲变量满足 $s+t+u=0$。

$$V=\exp\left(2\sum_{j\ge3,\ j\text{ odd}}\frac{\zeta(j)}j P_j\right),\quad P_j=s^j+t^j+u^j.$$

令 $a=P_2/2$，$b=stu$。幂和以 $3,0,2a$ 起始，满足 $P_j=aP_{j-2}+bP_{j-3}$。在总权重 n 上，把每种奇数 ζ 乘积当作一个形式标签，每个标签前面都有一个关于 a、b 的多项式。对 $n\ge3$，这些多项式在有理数上的秩，恰为满足 $1\le L\le n/3$ 且 $L\equiv n\pmod 2$ 的整数个数。

**证明。** 由递推式，奇数幂和按 b 的升幂展开，首项为 $j a^{(j-3)/2}b$。L 个因子的积以 $b^L$ 起始，系数非零。每个允许的 L 都能用 L−1 个 3 和一个剩余奇数实现。不同最低次幂给出三角形线性无关组。齐次性又只允许 $a^{(n-3L)/2}b^L$ 这些结构，故达到上界。推导来自已有振幅公式，不声称发现了新振幅。

| 权重 | 形式乘积数 | 运动学秩 | 核维数 |
|---:|---:|---:|---:|
|10|2|1|1|
|12|3|2|1|
|20|10|3|7|
|30|40|5|35|
|40|131|6|125|

权重 10 的贡献为 $a^2 b^2(4\zeta(3)\zeta(7)+2\zeta(5)^2)$。只看这一阶，无论如何改变散射角，都无法分别拟合两个乘积前的未知权重。若奇数 ζ 值手稿成立，由于系数矩阵满行秩且不同 ζ 单项式独立，允许的不同 a、b 幂次前的**数值系数**在代数数域上线性无关。这里说的是精确数值关系，不能直接推断任意实系数实验可观测量相互独立。形式秩无需新手稿。[计算脚本](gravitons.py)采用有理数消元。[结果表](graviton-ranks.csv)的 Hoffman 列是新手稿主张下多重 ζ 值环境空间的维数，和实际进入振幅的常数数目不同。

**最值得做的后续检验。** 选树级五引力子、权重 10。先统一归一化约定，减去已知因子化极点，施加动量守恒、交叉对称和在壳张量恒等式，保留独立极化。明确包括其他周期的基底，再抽取上述两个乘积的系数列。只要在合法运动学点算出一个非零二阶子式，就证明两列分离。若要判定仍为秩一，需要对所有合法点的恒等式。这里未计算五点结果。应先与 [Schlotterer、Stieberger 的符号振幅](https://arxiv.org/abs/1205.1516) 查重。

## 谁在做什么？

1. **高圈散射振幅。** [Dixon、Dulat，12 月 10 日](https://arxiv.org/abs/2612.16365) 用权重 11 的三重复余积和边界数据表示平面最大超对称杨–米尔斯理论的七圈六胶子 NMHV 振幅。[何颂](https://arxiv.org/abs/2611.08878)研究超出平面极限的三圈形状因子。可先检查边界常数是否有多余参数。基底定理本身不会选出允许的函数，也不会自动完成积分。
2. **弦论与 AdS。** [Alday、Hansen、Silva](https://arxiv.org/abs/2209.06223)用单值周期研究 AdS 振幅。[Nocchi 等](https://arxiv.org/abs/2606.09769)研究任意外腿数的世界面积分。[Claasen 与 Doroudiani](https://arxiv.org/abs/2602.19979)在一圈五点结果中发现多重 ζ 值、ζ 的对数导数和未识别常数，后二者超出普通多重 ζ 定理的直接覆盖。[Mohseni](https://arxiv.org/abs/2612.11903)讨论由两个四引力子耦合在对称等价下反求 IIB 真空的轴子和膨胀子参数。这是从振幅反推理论参数的具体范例。
3. **经典引力与引力波。** [Vanhove，12 月 3 日](https://arxiv.org/abs/2612.06116)综述后闵可夫斯基展开中 K3 及 Calabi–Yau 三重簇周期。可在非奇异代数运动学点选一个最大割积分，核查周期实现是否满足定理假设，再检验数值抵消是否保留到规范不变可观测量。带变量的函数族、正规化和波形精度仍需逐项研究。
4. **黑洞微观态。** [Pioline、Raj](https://arxiv.org/abs/2507.08551)研究 BPS 指数、广义误差函数和模拟模形式的补全。适合先在固定荷扇区核对穿墙公式。这条线关联更间接，不能据此改写天体黑洞熵。
5. **另一条 AI 物理成果。** [Nathaniel Craig](https://arxiv.org/abs/2610.09093) 在 [GPT 辅助下](https://openai.com/index/step-toward-defining-the-standard-model/)提出格点手征费米子的规范不变测度。若能稳固建立手征规范理论的非微扰定义，物理意义很大。此项工作早于本批算术手稿。

**何时才算突破？** 得到独立核验的新振幅系数，推出一整类物理量中某种周期必然消失的选择定则，或者以严格降维完成原先无法处理的计算。本次研究尚未达到这些标准。
