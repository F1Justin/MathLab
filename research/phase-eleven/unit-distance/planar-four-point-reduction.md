# 全平面四点扩张缩到第三分母层

设 \(H\) 是 1693 点七边形底图，\(A\) 是至多四个任意平面新增点。若 \(H\cup A\) 不能五染，则 \(H\cup(A\cap M_3)\) 也不能五染。因此这套底图的四点六色搜索可以局限在 \(M_3\)。本结论依赖一个纯几何排除，未判定 \(M_3\) 内的全部四点扩张。

由七点数域归约，若有非五染扩张，可只保留 \(K=\mathbb Q(e^{i\pi/21})\) 内的新增点。再取关于包含极小的新增点子集 \(T\)。至多三点的全平面扩张都可五染，故 \(|T|=4\)。对每个 \(x\in T\)，删去 \(x\) 后可五染，所以 \(x\) 在 \(H\cup T\) 中总度至少五。因为它至多有三个新增单位邻点，必至少有两个 \(H\) 单位邻点。 [七点数域归约](seven-outside-moser-reduction.md) · [全平面三点五染](planar-three-point-closure.md)

在 \(M_3\) 中，沿 294 个单位方向枚举所有至少两接触的新增位。在 \(K\setminus M_3\) 中，已有 6368 个恰两接触点和 14 个恰三接触点的精确坐标及旧邻点。若 \(T\) 含外点而其四点都有至少三个旧邻点，则 \(T\) 中的外点来自那 14 个三接触点。它们与 \(M_3\) 内至少三接触的候选位没有单位边，外点之间全体只有两条单位边。每个外点要达到总度五，须在这些外点中至少有两个单位邻点。仅两条边不可能构成非空的最小度二子图。因此 \(T\) 内若有外点，必有一个恰两接触的点在 \(T\) 中与其余三个点全相邻。 [双接触的完整坐标](double-contact-field-classification.md) · [外点三接触的边复算](planar-three-point-closure.md)

复算对每个外点固定一条来自 \(H\) 的单位步。在 7 上方两处估值至少为 \(-3\)，所以从 \(M_3\) 单位邻点来的步与该步之比必为 \(\delta^k\xi^j\)，其中 \(-6\le k\le6\)，\(0\le j<42\)。枚举这 546 个精确方向得到 538 条混合单位边。外点之间先作整数剩余筛，再逐条核对精确平方范数，得到 6893 条单位边。局部点之间继续用 294 个精确单位方向确定邻接。 [外点方向界](double-contact-field-classification.md#四点外部分支) · [几何及星心复算](planar-exterior/verify-exterior-four-attachments.py)

程序把所有外部两接触位和所有连接外点的局部两接触位作为候选星心，在每个星心枚举三个不同的新邻点，每组至少含一个外点。6643 个候选星心共给出 40484 组选择。用四点之间的实际单位边补足各自旧度后，没有一组的四点总度均达到五。因此 \(T\subseteq A\cap M_3\)，由 \(H\cup T\) 的非五染推出所述的局部非五染结论。 [穷尽回执](verification/exterior-four-attachments-kanako.log) · [计数](verification/exterior-four-attachments.json)

~~~sh
gzip -dc verification/k-double-contacts.json.gz > /tmp/k-double-contacts.json
python3 -B planar-exterior/verify-exterior-four-attachments.py /path/to/input \
  /tmp/k-double-contacts.json --source . --output /tmp/exterior-four-attachments.json --expect-closed
~~~
