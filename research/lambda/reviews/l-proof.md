# 单条缺线的完整正性区间：无有限扫描的解析证明

考虑 $u=-s-t$，
$$
 V=\prod_{q=s,t,u}\frac{\Gamma(1-q)}{\Gamma(1+q)},\quad
 G=V\left(1+\lambda\frac{stu}{(1+s)(1+t)(1+u)}\right),\qquad
 R_n(z)=n^2\lim_{s\to n}(n-s)\frac{G}{stu},\qquad z=1+\frac{2t}{n}.
$$
对实 $\lambda$，四维所有正质量层的 Legendre 系数非负，当且仅当
$$
 \boxed{-1\le\lambda\le3/4.}
$$
证明只涉及树级四点留数。正区间不构成有质量外态缝合或完整理论的充分条件。

## 1. 分解成两个开弦型因子

令
$$
 C_N(A,z)=\frac1{N!}\prod_{i=0}^{N-1}\left(\frac{Az}{2}+i-\frac{N-1}{2}\right).
$$
$V$ 的归一化留数为 $C_{n-1}(n,z)^2$。对 $n\ge3$ 取 $C=C_{n-1}(n,z)$、$E=C_{n-3}(n,z)$、$\mu=\lambda n/(n+1)$。则
$$
 C=\frac{n^2z^2-(n-2)^2}{4(n-1)(n-2)}E,\qquad
 \boxed{R_n=C\left[(1+\mu)C-\frac{\mu}{n-2}E\right].}
$$
确实，留数上的修正因子为 $1+\mu(z^2-1)/(z^2-(1-2/n)^2)$。最低两层单独为
$$
 R_1=1+\lambda/2,\qquad
 R_2=\frac{3-4\lambda}{9}P_0+\frac{6+4\lambda}{9}P_2 .
$$
第二层要求 $\lambda\le3/4$，任意高层的最高次项要求 $1+\lambda n/(n+1)\ge0$，取极限给出 $\lambda\ge-1$。反向由仿射性只须证明两个端点。

下文以 $[P_J]F$ 表示 Legendre 系数。两个多项式各系数非负时乘积仍如此，因为 $P_iP_j$ 的线性化系数为非负的 Clebsch–Gordan 系数平方。

## 2. 带尺度的双系数公式

对 $0\le J\le N$ 且 $N-J$ 偶，令 $r=N+1-J$、$b=(1+A-N)/2$。定义
$$
 L(x)=-\log(1-x),\quad H_b(x)=\frac{x}{L(x)(1-x)^b},\quad
 U(x,y)=xy\frac{1/L(y)-1/L(x)}{x-y}.
$$
使用开弦双围道投影的尺度版本（参照 arXiv:2201.11575 的双围道方法及 `all-levels/paper.tex` 第 3 节），有
$$
 [P_J]C_N(A,z)=\frac{2(2J+1)J!}{A^{J+1}}
 [x^{N+1}y^J]H_b(x)H_b(y)U(x,y)^J(1-y/x)^{-r}. \tag{1}
$$
先按 $y$ 展开。异奇偶投影为零。为明确公式对奇数阶也适用，以下给出推导。

二项式系数换元得
$$
 C_N=\operatorname{Res}_{w=0}\frac{e^{Azw/2}\,dw}{(2\sinh(w/2))^{N+1}} .
$$
Rodrigues 分部积分给 $\int_{-1}^1 e^{az}P_J(z)dz=\frac{a^J}{2^J J!}(1-\partial_a^2)^J[(e^a-e^{-a})/a]$。取 $a=Aw/2$，负端点经 $w\mapsto-w$ 后相对正端点符号为 $(-1)^{N+J}$，故同奇偶两项相等。用 Leibniz 恒等式
$$
 (1-\partial_a^2)^J(e^a/a)=J!e^{-a}\partial_a^J(e^{2a}/a^{J+1}).
$$
换成 $w$ 导数，将其分部积分到 $w^Je^{-Aw/2}/(2\sinh(w/2))^{N+1}$ 上，再用 $w-v$ 的 Taylor 系数提取导数。两次 $(-1)^J$ 消去，除去 (1) 的预因子后得到
$$
 \operatorname{Res}_{w=0}\operatorname{Res}_{v=0}
 \frac{e^{A(w+v)/2}(w-v)^J\,dw\,dv}
 {(wv)^{J+1}(2\sinh((w-v)/2))^{N+1}},\qquad |v|\ll|w|.
$$
置 $w=L(x),v=L(y)$，由 $2\sinh((w-v)/2)=(x-y)/\sqrt{(1-x)(1-y)}$ 得 (1)。

$U$ 的常数项为 1，其余系数非负，因为 $x/L(x)=\int_0^1(1-x)^u du$ 的所有正次系数为负，代入差商即得。记
$$
 h_i=[x^i]H_1(x)=\int_0^1\frac{(u)_i}{i!}\,du>0,
 \qquad H_2=H_1/(1-x).
$$
这里 $(u)_i$ 表示上升阶乘。$C$ 和 $E$ 的尺度均为 $A=n$，分别对应 $b=1,2$。因此两者 Legendre 系数都非负，已完成 $\lambda=-1$。

## 3. 比较相邻两个同奇偶阶的系数

证明对 $n\ge5$ 及所有 $J$ 有
$$
 [P_J]E\le\frac{14n}{9}[P_J]C. \tag{2}
$$
只需考察 $J\le n-3$ 且 $n-1-J$ 偶。此时在 $C$ 的公式中 $r=n-J\ge3$，而 $E$ 的公式中为 $r-2$。两式预因子完全相同。取公共非负级数 $U(x,y)^JH_1(y)$ 的单项式 $x^py^q$，置 $a=J-q$、$D=n-p+a$。若 $a<0$ 或 $D<0$，两者都没有贡献。约定负指标系数为零。对其余单项式，$C$ 的贡献为
$$
 \binom{r+a-1}{a}h_D .
$$
$E$ 有额外的 $1/(1-y)$，因此贡献为
$$
 \sum_{i=0}^a\binom{r-3+a-i}{a-i}[x^{D-2-i}]H_2(x)
 \le \binom{r-2+a}{a}[x^{D-2}]H_2(x).
$$
其中使用 $H_2$ 系数为 $h$ 的前缀和。由积分表示，$h_i$ 不增。故对应贡献之比至多为
$$
 \frac{r-1}{r+a-1}\frac{[x^{D-2}]H_2}{h_D}
 \le \frac{n-1-a}{n-1}\frac{\sum_{i=0}^{d-2}h_i}{h_d},\qquad d=n+a . \tag{3}
$$
用到了 $r\le n-a$ 以及 $D\le d$。右端不要求两个最大值在同一单项式达到。

### 关键初等估计

对所有 $d\ge5$，
$$
 \frac{\sum_{i=0}^{d-2}h_i}{h_d}<\frac{14d}{9}. \tag{4}
$$
取 $g_i=(2/3)_i/i!$。从 $i=1$ 开始，$h_i/g_i$ 单调不减，因为相邻项比较等价于
$$
 \int_0^1(u-2/3)(u)_i\,du\ge0 .
$$
确实 $\int_0^1(u-2/3)u\,du=0$，而其余因子 $\prod_{l=1}^{i-1}(u+l)$ 单调增加，故在积分中以下界替换为其在 $2/3$ 的值时不等式成立。$h_1/g_1=3/4$，$h_0=g_0=1$，所以单独处理第零项得
$$
 \frac{\sum_{i=0}^{d-2}h_i}{h_d}
 \le \frac{\sum_{i=0}^{d-2}g_i}{g_d}+\frac1{3h_d}
 =\frac{3d}{2}-\frac{d}{d-1/3}+\frac1{3h_d}.
$$
具体地，$h_0\le h_d g_0/g_d+1/4$，故最后的校正项甚至可换成 $1/(4h_d)$。前缀和来自 $(1-x)^{-5/3}$。由加权算术几何平均不等式，
$$
 \frac{(u)_d}{d!}=\prod_{l=1}^d(1-1/l+u/l)\ge u^{\mathcal H_d},\qquad
 \mathcal H_d=\sum_{l=1}^d1/l .
$$
因此 $1/h_d\le1+\mathcal H_d$。当 $d\ge5$，$\mathcal H_d\le2+d/6$，可从 $d=5$ 及递增量至多 $1/6$ 直接验证。代回得 (4)。由 $(n-1-a)(n+a)/(n-1)\le n$，(3)–(4) 给出 (2)。

## 4. 正端点及低层

$\lambda=3/4$ 时 $\mu=3n/[4(n+1)]$。括号因子的所有分波非负只需
$$
 \frac{14n}{9}\le\frac{(1+\mu)(n-2)}{\mu}
 =\frac{(7n+4)(n-2)}{3n}.
$$
等价于 $7n^2-30n-24\ge0$，从 $n=5$ 起成立。于是 (2) 与乘积正性完成所有 $n\ge5$。

$n=4$ 时括号直接为 $11P_1/75+64P_3/75$。$n=3$ 时括号为 $-11P_0/64+75P_2/64$，不能单独作正性断言；完整留数为
$$
 R_3=\frac{17}{128}P_0+\frac{93}{224}P_2+\frac{405}{896}P_4.
$$
最低两层由第 1 节公式成立。这完成两端点及整个区间的证明。

若外部四引力子仅取标准 MHV 及置换，同螺旋度分波为上述标量系数，相反螺旋度矩阵由 $P_j d^4_{\lambda\lambda'}$ 的 Clebsch–Gordan 外积给出，故同一区间也正好给出所有外部螺旋度的质量极点半正定性。
