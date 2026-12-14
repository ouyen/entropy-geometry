# 从逐自旋增长到高能留数的定量下界

**复核结论。** 所提全逆幂可和结论成立。若候选极点计数为 $O(T)$，可以进一步给出依赖产生区间的最优主指数。以下论证不使用任何无穷叠加态的交叉。

## 假设

取 $I=[a,b]$，$0<a<b$，避开所有极点。设 $f_j(0)=1$，$\epsilon_j=\|f_j\|_{L^2(I)}$ 且 $\sum_j\epsilon_j^2<\infty$。

* $f_j$ 在复平面单值亚纯，极点取自共同局部有限集合 $\Lambda$，零不在其中。对 $|p|\le T_0$ 的点，阶数有共同上界 $m_p$，其余极点简单。缺席的极点按零主部计。对固定非负整数 $k$，
\[
 M_j=\sum_{|p|>T_0}|r_j(p)|\,|p|^{-k}<\infty,\qquad r_j(p)=\operatorname{Res}_p f_j .
\]
* 对每个 $j$ 有趋于无穷的避极点圆周序列，在这些整圆上 $\sup_{|z|=R}|f_j(z)|\le C_j R^{N_j}$。次数、常数、半径序列都可依赖 $j$。
* 对每个 $j$ 有趋于正无穷的实序列 $x$，离其所有实际极点至少 $\delta_j>0$，且 $|f_j(x)|\le C'_j x^L$。只要求指数 $L$ 共同。若距离仅为 $\delta_j x^{-B}$，固定 $B\ge0$，证明中把次数上界的 $k$ 换成 $k+B$ 即可。

## 第一步：减除后没有任意高次的接触项

令 $R_j$ 为所有低点主部之和。写
\[
 S_j(z)=\sum_{|p|>T_0}r_j(p)\frac{z^k}{p^k(z-p)},\qquad
 A_j=f_j-R_j-S_j .
\]
级数在避极点紧集上正常收敛，$A_j$ 整。对每个 $m\ge k$ 且 $m>N_j$，将 $(f_j-R_j)(z)/z^{m+1}$ 沿所给大圆积分，极限为零，故
\[
 [z^m](f_j-R_j)=-\sum_{|p|>T_0}\frac{r_j(p)}{p^{m+1}}=[z^m]S_j .
\]
此处 $R_j$ 是真有理函数，$m\ge0$ 时其大圆贡献消失。无需在所给圆周上控制 $S_j$。所以 $A_j$ 是次数暂可依赖 $j$ 的多项式。沿所选实序列 $|S_j(x)|\le x^k M_j/\delta_j$，$R_j(x)=O_j(1/x)$。非零多项式在任何正实无穷子列上都有自身首项渐近，故
\[
 \deg A_j\le d_0=\max(k,\lfloor L\rfloor).
\]

## 第二步：固定截断半径

取 $T>\max(T_0,2b)$，设
\[
 P_T(z)=\prod_{|p|\le T}(1-z/p)^{m_p},\qquad d_T=\deg P_T,
\]
其中高点 $m_p=1$。把 $S_j$ 分成 $|p|\le T$ 的有限部分与远尾。在乘以 $P_T$ **之前**将远尾展开到总次数 $n\ge d_0$。单个远尾核的精确余项是
\[
 \frac{z^{n+1}}{p^{n+1}(z-p)}.
\]
乘以 $P_T$ 后所得截断多项式 $q_{j,T,n}$ 次数至多 $n+d_T$，因为有限部分消掉分母后次数至多 $d_T+k-1$。并且
\[
 q_{j,T,n}(0)=1,\qquad
 \|P_T f_j-q_{j,T,n}\|_{\infty,I}
 \le \|P_T\|_{\infty,I}M_j\,
 \frac{b^{n+1}T^{k-n-1}}{T-b}.
\]
尤其低能主部系数完全无需统一界。

令 $\rho=(\sqrt b+\sqrt a)/(\sqrt b-\sqrt a)>1$。任意次数至多 $m$ 的多项式 $q$ 满足
\[
 |q(0)|\le \frac{m+1}{\sqrt{b-a}}\,\rho^m \|q\|_{L^2(I)}.
\]
证明是将 $I$ 映到 $[-1,1]$，在正交归一 Legendre 基上用 Cauchy–Schwarz。外点绝对值 $u=(a+b)/(b-a)$，由 Legendre 积分公式 $|P_\ell(u)|\le(u+\sqrt{u^2-1})^\ell=\rho^\ell$。

固定 $D>\rho$，对每个固定 $T>bD$ 且 $T>\max(T_0,2b)$ 可吸收次数偏移及线性因子，得到
\[
 1\le C_T D^n\{\epsilon_j+M_j (b/T)^n\}.
\]
取 $n$ 为不小于 $d_0$ 及 $\log[2C_T(1+M_j)]/\log[T/(bD)]$ 的最小整数，则
\[
 \epsilon_j\ge c_T(1+M_j)^{-\beta_T},\qquad
 \beta_T=\frac{\log D}{\log[T/(bD)]}.
\]
由于 $D$ 与 $T$ 无关，$\beta_T\to0$。对每个 $\alpha>0$ 先固定使 $2\beta_T<\alpha$ 的 $T$，再求和即得
\[
 \boxed{\sum_j(1+M_j)^{-\alpha}<\infty\quad(\alpha>0).}
\]
$C_T$ 可以极快增长，不妨碍此结论。这控制的是按 $M_j$ 排序的计数函数，不能直接声称原自旋编号上逐项超越一切幂。稀疏例外仍可能存在。

## 第三步：线性计数谱的加强与尖锐性

若 $\#\{|p|\le T\}=O(T)$，则 $d_T=O(T)$，且 $0$ 与极点集距离为正给出 $\|P_T\|_{\infty,I}\le e^{O(T)}$。取 $T=n/\log n$，直接代入未吸收次数的估计得
\[
 1\le \exp[(\log\rho+o(1))n]\left(\epsilon_j+
 M_j\exp[-(1+o(1))n\log n]\right),
\]
各 $o(1)$ 对 $j$ 一致。已知 $M_j\to\infty$，对固定 $\delta>0$ 取 $n=\lceil(1+\delta)\log M_j/\log\log M_j\rceil$，第二项连同外因子趋零。再令 $\delta\downarrow0$，得到
\[
 \limsup_{j\to\infty}\frac{\log(1/\epsilon_j)\,\log\log M_j}{\log M_j}\le \log\rho .
\]
因此任意 $c>2\log\rho$ 都有 $\sum_{j:M_j>e^e}\exp[-c\log M_j/\log\log M_j]<\infty$。等价地，$\log\#\{j:M_j\le X\}\le(2\log\rho+o(1))\log X/\log\log X$。

该主指数在上述抽象假设下不可改善。令 $T_n^{\rm Ch}$ 为 Chebyshev 多项式，
\[
 f_n(z)=
 \frac{T_n^{\rm Ch}((2z-a-b)/(b-a))}{T_n^{\rm Ch}(-(a+b)/(b-a))}
 \prod_{\ell=1}^n(1+z/\ell)^{-1}.
\]
其零点值为一，实轴远端有界，逐函数无穷远次数为零，极点为负整数。$I$ 上 $\epsilon_n\le2\sqrt{b-a}\,\rho^{-n}$。在 $-\ell$ 处乘积的留数模为 $\ell\binom n\ell$，多项式比值模至多 $(C_I n)^n$，故 $\log M_n\le n\log n+O_I(n)$。仅取最后一个极点便得到反向 $\log M_n\ge n\log n-O_I(n)-k\log n$。于是上式的 $\log\rho$ 达到。若每个 $n$ 重复 $\lfloor\rho^{2n}/n^2\rfloor$ 次，仍有平方可和而计数的主指数 $2\log\rho$ 达到。这是分析层面的尖锐性，并非物理散射模型。

## 红队检查

1. 高极点若允许高阶，单控留数会遗漏其余主部。例如先固定 $T_0$，取 $p>T_0$，$f_j=(1+z/p)^{-2j}$ 具有零留数和指数小产生率。即便要求阶数统一为二，也可取 $f_j(z)=\sum_{\ell=1}^j c_{\ell,j}(1+z/(p+\ell))^{-2}$，用有理插值控制系数。一个明确构造是 $g_j(z)=\prod_{\ell=1}^j(1+z/(p+\ell))^{-1}$，取 $f_j=g'_j/g'_j(0)$。所有极点纯二阶，$M_j=0$，在 $I$ 上 $|f_j(x)|\le g_j(x)=O(j^{-a})$，必要时取 $j=2^m$ 子列即可。须要求高点简单或控制全部主部。
2. 实序列条件不可仅由逐态圆周界替代。$f_j=(1-z/b)^j$ 无极点，逐态多项式且产生率指数小，但不存在固定 $L$。
3. 高能留数绝对和与分布界不同。若实极点有一致间距，逐个用平移测试函数提取留数，可从统一缓增跳跃推出某个较大固定 $k$ 的统一 $M_j$。若有极点碰撞或间距过快缩小，须独立控制。全逆幂结果允许 $M_j$ 本身随自旋增长，且不要求统一的解析延拓范数。
