# 有限广义四边形的支配数

**定理。** 对任意有限广义四边形 \({\rm GQ}(s,t)\)，\(s,t\ge1\)，其点线关联图 \(F\) 满足
\[
                              \gamma(F)=2st+1.
\]

[Héger 与 Hernandez Lucas，*Dominating sets in finite generalized quadrangles*，Ars Math. Contemp. 19 (2020), 61–76](https://doi.org/10.26493/1855-3974.2106.423) 的定理 2.1 给出了上界。其定理 2.2、3.1 证明了 \(\min(s,t)=1\) 或 \(|s-t|\le3\) 时的等号。本文回答[原文第 5 节定理 5.1 后的第一个问题](https://amc-journal.eu/index.php/amc/article/download/2106/1559#page=15)，即一般 \(s,t\) 的上界是否锐利。

## 未含选点的线

每条线含 \(s+1\) 个点，每个点通过 \(t+1\) 条线，两点至多共一线。给定线外一点，过该点恰有一条线与给定线相交。因此点总数为 \((s+1)(st+1)\)。事实上，固定一条线，从其每一点沿另外 \(t\) 条线各走到其余 \(s\) 个点，线外每点恰被计到一次。点线互换即为参数 \((t,s)\) 的对偶。

设一个支配集选了 \(a\) 个点、\(b\) 条线。记 \(\mathcal L_0\) 为不含选点的全部线。支配性迫使这些线都已选。若
\[
                             d=(s+1)t-a\ge0,
\]
则
\[
 (s+1)(st+1)\le a+sb+\frac{|\mathcal L_0|}{d+1}
             \le a+b\left(s+\frac1{d+1}\right).                    \tag{1}
\]

为证 (1)，固定 \(L\in\mathcal L_0\)。恰有 \((s+1)t\) 条其他线与 \(L\) 相交。其中至多 \(a\) 条含选点，因为每个选点均在 \(L\) 外，只能落在其中一条线上。因此 \(L\) 至少遇到 \(d\) 条同属 \(\mathcal L_0\) 的其他线。这是原文引理 2.8 的投影计数。

对 \(P\in L\)，记 \(m_P\) 为过 \(P\) 的 \(\mathcal L_0\) 中的线数。把该点的一个单位在这些线间均分，令 \(J=\sum_{P\in L}(m_P-1)\ge d\)。因 \(m_P\le J+1\)，有
\[
 \sum_{P\in L}\frac1{m_P}
   =s+1-\sum_{P\in L}\frac{m_P-1}{m_P}
   \le s+1-\frac J{J+1}
   \le s+\frac1{d+1}.                                               \tag{2}
\]
将各条线的份额相加，正好得到 \(\mathcal L_0\) 覆盖的不同点数。其余已选线各含选点，故每条至多再覆盖 \(s\) 个未选点。全部未选点都要被已选线覆盖，得到 (1)。

## 下界与等号构造

若有大小至多 \(2st\) 的支配集，可补至恰有 \(2st\) 个顶点。必要时换到对偶，设
\[
                       a=st+x,\qquad b=st-x,\qquad x\ge0 .
\]
仅用 \((s+1)(st+1)\le a+(s+1)b\) 即得 \(sx\le st-s-1\)，所以 \(d=t-x\ge0\)。但
\[
 \begin{aligned}
 &(d+1)\bigl((s+1)(st+1)-a-sb\bigr)-b\\
 &\qquad=(d+1)\bigl(s+1+(s-1)x\bigr)-(st-x)\\
 &\qquad=\bigl((s-1)x+1\bigr)d+s+1>0,
 \end{aligned}
\]
与 (1) 矛盾。

为完整起见，复述原文定理 2.1 的构造。取一点 \(P\) 及过它的一条线 \(\ell\)。选 \(P\)、过 \(P\) 的其余 \(t\) 条线上除 \(P\) 外的所有点，以及过 \(\ell\) 上除 \(P\) 外各点且异于 \(\ell\) 的全部线。共选 \(1+st+st\) 个顶点。线外一点到 \(\ell\) 的唯一投影若为 \(P\)，该点已选，若为其他点，则投影线已选。\(\ell\) 上其余点也被选线覆盖。对于不过 \(P\) 的线，若与 \(\ell\) 相交则它已选，若与 \(\ell\) 不交则从 \(P\) 到它的投影点已选。过 \(P\) 的线均含选点。这就达到下界。∎

## 文献核查范围

2026 年 12 月 12 日核对了[期刊原文](https://amc-journal.eu/index.php/amc/article/download/2106/1559)的定义 1.2、定理 2.1、引理 2.8、定理 3.1 和第 5 节。检索使用原文题名、两位作者姓名，以及 generalized / generalised quadrangles 与 domination number、dominating sets、2st+1 的组合，并查找 arXiv、Zenodo、AIRR、aiXiv 的相关记录。检索到的[关联图边支配论文](https://doi.org/10.1002/jcd.21925)和[识别码预印本](https://arxiv.org/abs/2612.06483)研究的参数各异。本次检索未找到一般等式的在先证明，首发优先权仍待进一步核查。
