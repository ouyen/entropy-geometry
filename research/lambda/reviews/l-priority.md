# 单项卫星形变的优先权和高点约束

**完全相同的四点族已发表。** 令 $V=\prod_q\Gamma(1-q)/\Gamma(1+q)$，$q=s,t,u$，$s+t+u=0$。记 $D=\prod_q(1+q)=1+st+tu+us+stu$。则
$$
\frac{V_2}V=1-\frac{2stu}{D},\qquad
\frac{G_\lambda}{stu}=\frac V{stu}+\lambda\prod_q\frac{\Gamma(1-q)}{\Gamma(2+q)}.
$$
文献参数为 $\epsilon=-\lambda$。比较时须把 VS 项写成 $-\prod_q\Gamma(-q)/\Gamma(1+q)$。

## 正性

- [Arkani-Hamed、T.-C. Huang、Y.-t. Huang，The EFT-Hedron，2012.15849，第 88 页，式 (12.5)–(12.6)](https://arxiv.org/abs/2012.15849) 给出同族并用两个开弦留数的乘积说明 $0<\epsilon<1$ 的正性。端点由逐项连续性获得。即 $-1\le\lambda\le0$ 已有解析论证。建议复写低层例外，特别是第二层不能机械照抄带负下标的多项式。
- [Häring 与 Zhiboedov，2311.13631，式 (3.4) 后](https://arxiv.org/abs/2311.13631) 对四维 MHV 引力子给出更一般的多项卫星基，明列同一族及上述区间。其数值自举并未提供本族正参数一侧的全层解析证明。
- [Albert、Knop、Rastelli，2406.12959，第 31–32 页，式 (4.11) 与图 11](https://arxiv.org/abs/2406.12959) 在**十维**将范围数值延伸至 $-3/16\le\epsilon\le1$，即 $-1\le\lambda\le3/16$，原文明确称数值检查至很高层。不能据此给四维套用相同上端点。
- 自行核算，在第 $n$ 层最高次项相对 VS 的比例为 $1+\lambda n/(n+1)$，故 $\lambda\ge-1$。第二层去掉正因子后为 $(1+2\lambda/3)z^2-2\lambda/3$，在 $D_{\rm spacetime}$ 维的标量投影要求 $\lambda\le 3/[2(D_{\rm spacetime}-2)]$。四维给出 $3/4$，十维给出 $3/16$。这些只是必要界。本次未找到对四维正参数侧完整区间的全层解析证明。若证明成立，新意应定位于该侧的充分性与严格端点。

## 五、六点

[2311.13631 结论](https://arxiv.org/abs/2311.13631) 将具体幺正卫星模型的高点因子化留待研究。[Basile、Remmen、Staudt，2603.04485，§III 开头、§III.C 和 §IV](https://arxiv.org/abs/2603.04485) 用多点正性排除特定开弦 $\widetilde f_4$ 形变，明确说未直接检验闭弦形变。[2610.01101 附录 I](https://arxiv.org/abs/2610.01101) 的卫星反例与 [2612.00152](https://arxiv.org/abs/2612.00152) 的任意点唯一性亦属平面开弦。此次未发现一般引力假设下对该闭弦族 $\lambda\ne0$ 的完整五、六点正范数构造或普适排除证明。

**已有六点条件可立即排除带特定对称性的完成。** [Berman 等，2607.14230v2，式 (1.4) 和 §5](https://arxiv.org/abs/2607.14230v2) 在四维最大超对称、$SU(4)\times SU(4)$、树级因子化及特定标量宇称下要求 $\kappa^2g_3=g_0^2/2$，等价于 $\log G$ 中 $(stu)^2$ 的系数为零。由
$$
\log(G_\lambda/V)=\log(1+st+tu+us+(1+\lambda)stu)-\log(1+st+tu+us+stu)
$$
可知该系数为 $-\lambda(2+\lambda)/2$。另一根 $-2$ 违反最高次项必要界，故只余零形变。这是已有六点约束的直接推论，不能概括成纯四引力子正性或普通引力规范不变性的结论。

**检索范围。** 核对 INSPIRE 对 [2406.12959](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A2800555) 与 [2311.13631](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A2725982) 的被引标题，按全文 satellite 与 Virasoro–Shapiro、摘要与题名组合检索并阅读相关 arXiv 原文。不同参数化、尚未收录的文献仍可能遗漏。
