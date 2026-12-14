# Regge 极限、冲量参数与时间延迟

## 可严格陈述的结果

对固定有界实参数 $\lambda$，包括全部四点正性区间，可以定义一个平滑、限于前向实物理角窗的 Born 冲量参数相位。在四维中先比较两条不同冲量参数的路径，去掉相同的红外常数。取固定方向 $0\le b<b'<\infty$，对中心能量足够高的平滑束流，**小冲量参数相对大冲量参数的实相位能量导数严格为正**。这个结论对下文具体的 Fourier 定义成立，阈值可与 $b,b'$ 无关。$\lambda$ 对主扩散项只产生次领先修正。不能借此选择 $\lambda=0$，也不能推出完整 S 矩阵具有微观因果性。

## 1. 精确实片表达及 Regge 残数

取相同螺旋度弹性振幅 $\mathcal M=\kappa^2s^4G_\lambda/(stu)$，相位约定使 Einstein 前向极点为 $+\kappa^2s^2/x$，其中 $x=-t>0,u=x-s$。定义 $F=x\mathcal M/(\kappa^2s^2)$。反射公式给
$$
 F(s,x)=
 \left[\frac{\Gamma(s-x)}{\Gamma(s)}\right]^2
 \frac{\Gamma(1+x)}{\Gamma(2-x)}
 \left[1-x-\lambda x\frac{s(s-x)}{(1+s)(s-x-1)}\right]
 \left[\cos\pi x-\cot(\pi s)\sin\pi x\right].
$$
在 $s+i0$ 意义下使用此式，$x\le\eta s$，固定 $0<\eta<1$，取 $s$ 足够大。$F(s,0)=1$。对于固定 $x$，方括号振荡因子以前的部分为
$$
 s^{-2x}\left[H_\lambda(x)+O_x(s^{-1})\right],
 \qquad H_\lambda(x)=\frac{\Gamma(1+x)}{\Gamma(2-x)}[1-(1+\lambda)x].
$$
是加性估计，经过零点仍然有效。$s$ 在上半平面远离实轴时，振荡因子趋于 $e^{i\pi x}$。实轴上逐点取极限错误。对 $\lambda>0$，残数的零点移至 $x=1/(1+\lambda)<1$，该处出现的变号不是时间超前的判据。

## 2. 红外安全量与能量平滑

取 $0\le\rho\le1$ 光滑，在零附近为一，支撑于 $x/s<\eta$。令 $x=|\boldsymbol q|^2$，定义
$$
 \Delta\chi(s;b,b')=
 \frac1{2s}\int\frac{d^2\boldsymbol q}{(2\pi)^2}
 (e^{i\boldsymbol q\cdot\boldsymbol b}-e^{i\boldsymbol q\cdot\boldsymbol b'})
 \rho(x/s)\mathcal M(s,-x)
 =\frac{\kappa^2s}{8\pi}\int_0^\infty\frac{dx}{x}
 [J_0(b\sqrt x)-J_0(b'\sqrt x)]\rho(x/s)F(s,x).
$$
此处采用 $S=e^{i\chi}$ 的 Born 归一化，另一常用约定为 $\chi=2\delta$。四维单条路径的实相位有对数红外发散，式中的差在 $x=0$ 可积。$|\boldsymbol q|^2=-t$ 是定义这一前向变换的变量，只有小角下才可直接等同于实际横动量平方。

令 $W\ge0$ 为支撑在 $(-1,1)$ 的光滑归一化函数，$W_S(s)=S^{-1/2}W((s-S)/\sqrt S)$。定义相对能量导数
$$
 \mathcal T_S(b,b')=\frac{8\pi}{\kappa^2}
 \int W_S(s)\,\partial_s\operatorname{Re}\Delta\chi(s;b,b')\,ds .
$$
先按分布求导再平滑。$\partial_{\sqrt s}=2\sqrt s\,\partial_s$，若直接平均质心能量导数，吸收正因子 $2\sqrt s$ 到核内并重新归一化即可，估计不变。此定义是线性 Born 量，不等于共振附近精确相位的导数。

对 $s+i0$，$\cot(\pi(s+i0))=-i[1+2\sum_{l\ge1}e^{2\pi ils}]$ 为分布 Fourier 级数。各非零频率与 $W_S$ 配对后在固定 $x$ 紧集上任意逆幂小。对于 $\partial_s[s\rho F]$，先把导数移至 $W_S$，再对频率积分分部 $N$ 次。每次击中束流带来 $S^{-1/2}$，击中固定 $x$ 的缓变 Gamma 比值带来 $O(S^{-1})$，总量至多 $O(S^{(1-N)/2}l^{-N})$，固定次数 $x$ 导数只额外损失对数。故可以精确地在渐近展开中用 $-i$ 代替余切。无能量平滑时，余切导数会在接近每个共振处变大。

## 3. 为什么小 x 近似可以进入此积分

对固定 $x$ 区间，Gamma 比值及其固定阶导数的 Stirling 估计一致。大 $x$ 区域另作处理，不把固定转移动量的 Regge 近似延伸到无穷。实际有
$$
 \frac{\Gamma(1+x)}{\Gamma(2-x)}
 =-\frac{\sin\pi x}{\pi}\Gamma(1+x)\Gamma(x-1),\qquad x\ge2 .
$$
故非余切部分的包络受多项式乘 $\mathrm B(x,s-x)^2$ 控制。对 $2\le x\le\eta s$，Stirling 给指数因子
$$
 \exp[-2s\,h(x/s)],\qquad h(v)=-v\log v-(1-v)\log(1-v).
$$
同样的指数界乘上固定幂次代价适用于所需混合导数。对 $A\le x\le\sqrt s$，此指数至多 $s^{-x}$；对 $\sqrt s\le x\le\eta s$ 至多 $e^{-c_\eta\sqrt s}$。先固定有限次分部积分所需导数，再取充分大的常数 $A$，即可令 $x\ge A$ 对下文各加权范数的贡献任意逆幂小。对余切分布也可用同一有限次分部积分，导数击中窗边缘时仍有指数抑制。任意两个这类前向角窗的差只在 $x$ 与 $s$ 同阶处，故对该渐近结果无影响。反向 $u=0$ 极点和非物理 $x>s$ 区域始终没有纳入。

## 4. 统一正号与形变效应

令 $L=2\log S$，$v=Lx,\ y=b^2/(4L),\ y'=b'^2/(4L)$。记
$$
 A_S(v)=\left.\int W_S(s)\partial_s
 \operatorname{Re}[s\rho(x/s)F(s,x)]\,ds\right|_{x=v/L}.
$$
上述估计和 $H_\lambda(x)=1-(2\gamma+\lambda)x+O(x^2)$ 给
$$
 A_S(v)=e^{-v}\left(1-c_\lambda\frac vL\right)+R_S(v),\qquad
 c_\lambda=2\gamma+\lambda+2,\qquad
 R_S(0)=0,\quad
 \int_0^\infty(1+v)|R_S'(v)|\,dv=O(L^{-2}).
$$
其中 $\gamma$ 为 Euler 常数，额外的 2 来自 $\partial_s s^{1-2x}$。为核查余项界，在 $0\le x\le A$ 用 $\log(s/S)=O(S^{-1/2})$ 和光滑 Taylor 余项，$R_S$ 及其 $v$ 导数均受 $C_A e^{-v}(1+v)^2(L^{-2}+S^{-1/2})$ 加任意逆幂平滑误差控制。$v\ge AL$ 用上一节尾界。实部的 $\cos\pi x$ 没有一次项。

令 $U_S(y)=\int_0^\infty[J_0(2\sqrt{yv})-1]A_S(v)\,dv/v$，则 $\mathcal T_S=U_S(y)-U_S(y')$。利用 $y\partial_y J_0=v\partial_v J_0$，分部积分给
$$
 -yU_S'(y)=1-e^{-y}-\frac{c_\lambda}L y e^{-y}
 +O\left(\frac{\min(y,1)}{L^2}\right).
$$
余项来自 $\int_0^\infty[J_0(2\sqrt{yv})-1]R_S'(v)\,dv$，由 $|1-J_0(2\sqrt{yv})|\le\min(yv,2)$ 一致控制。主项 $1-e^{-y}\ge(1-e^{-1})\min(y,1)$，故充分大 $S$ 时所有 $y>0$ 导数均为负。任意两条 $b<b'$ 的相对量严格为正。

若 $y,y'$ 保持有界，积分后有
$$
 \mathcal T_S=\operatorname{Ein}(y')-\operatorname{Ein}(y)
 -\frac{2\gamma+\lambda+2}{L}(e^{-y}-e^{-y'})
 +O(L^{-2}),\qquad
 \operatorname{Ein}(y)=\int_0^y(1-e^{-r})\,dr/r .
$$
故正 $\lambda$ 的相对延迟比标准弦小，负 $\lambda$ 则增大，比较固定 $0\le y<y'$ 时的首个非零修正即可。固定 $b,b'$ 时主项为 $(b'^2-b^2)/(4L)$，形变与标准弦之差为 $-\lambda(b'^2-b^2)/(4L^2)+O_{b,b'}(L^{-3})$，这里使用上面的导数误差界。把形变相对标准弦的负差值解读为绝对时间超前没有依据。

## 5. 极化与物理边界

在通常的前向螺旋度相位下，相反螺旋度的守恒分量多出 $(1-x/s)^4$，不改变上面的精度。交换分量含 $(x/s)^4 e^{\pm8i\phi}$，角积分给 $J_8$ 及冲量方向相位。对同一冲量方向比较两条路径时，交换分量的 $-y\partial_y$ 可用相同分部积分；$|J_8(2\sqrt{yv})|\le C\min(yv,1)$，其权函数导数的相同加权范数为 $O(S^{-4}L^{-4})$ 加超多项式小误差。因此在这一基下的厄米实部，交换项不足以逆转主对角的正号。比较不同方向或随动量变化的外态基时，应先规定极化运输。

严格结果针对受控的前向 Fourier 变换和能量平滑的 Born 系数。应用为实际波包时延仍需小角、大角动量和适用的微扰或 eikonal 重求和区间。固定引力耦合后单独把 $S$ 送到无穷远不保证这些条件。还未计入非弹性通道、辐射、共振宽度或完整 Wigner–Smith 矩阵。实轴平均不能替代复能量全局增长条件。尤其非局域高点构造的整顶角在某些方向快速增长，四点检验不能证明这种构造的微观因果性。
