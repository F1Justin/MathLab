# 两旧接触点的数域分类

设 \(H\) 为 1693 点七边形底图，\(K=\mathbb Q(\xi)\)、\(\xi=e^{i\pi/21}\)。在 \(K\setminus M_3\) 中，恰有 6368 个点分别接触两个 \(H\) 点，另有 14 个点分别接触三个 \(H\) 点。完整精确坐标由旧点对的圆交点公式恢复，其中三接触清单与先前的独立全平面回执逐项一致。任何非五染的至多七点扩张都存在一个全在 \(K\) 内的非五染子图，因此对四点扩张，只需从这批域内外点和局部候选位中选择新增点。 [七点域外归约](seven-outside-moser-reduction.md)

## 公共点公式

以 \(P=Sp\)、\(Q=Sq\)、\(S=343\) 表示一对不同旧点的整数环坐标。令 \(d=Q-P\)、\(D=d\bar d\)、\(\Gamma=3D(4S^2-D)\)。若 \(D>4S^2\)，两圆无交点。若 \(D=4S^2\)，唯一交点的放大坐标是 \((P+Q)/2\)，属于 \(K\)。若 \(D<4S^2\)，两个交点的放大坐标是

\[
 X_\pm=\frac{P+Q}{2}
       \ \pm\ \frac{\sqrt{-3}\,d}{6D}\sqrt{\Gamma}.
\]

当 \(\Gamma\) 在 \(K\) 中有平方根时，两点都在 \(K\)。否则它们生成同一个二次域 \(K(\sqrt{\Gamma})\)，并在该域非平凡的 \(K\)-自同构下互换。若一个交点在 \(M_3\)，则另一个也在 \(M_3\)，因为 \(P+Q-X_\pm=X_\mp\)，而 \(p,q\in M_2\)。因此可整对扣除已有 \(M_3\) 交点的旧点对。 [已知交点与全平面三接触证书](planar-three-point-closure.md)

## 余数筛与准确平方根

剩余筛用 16 个满足 \(p\equiv1\bmod42\) 的素数。在每个素数下，将 \(\xi\) 化为 42 阶根单位的六对共轭评价。\(D\) 的剩余值由两个相应的坐标差相乘得到。若 \(\Gamma=b^2\) 且 \(b\in K\)，则 \(b\) 是代数整数，因而 \(\Gamma\) 在所有剩余域中都是平方。任一个失败的剩余评价即可排除旧点对，剩余值为零照常保留。筛查同时用向外取整的坐标盒排除距离严格大于二的点对。 [区间与剩余筛](planar-exterior/k-double-contact-sieve.cpp)

若 \(D<4S^2\)，则 \(\Gamma\) 在通常嵌入下为正，其在 \(K\) 中的任何平方根都是实代数整数，属于最大实子域。对六个实嵌入下的 \(\sigma(\Gamma)\) 作严格有理区间估计。若其中一个为负，便排除了平方根。其余情形对每个 \(\sigma(b)\) 取符号和 \(\sqrt{\sigma(\Gamma)}\) 的向外取整区间。固定通常嵌入为正，总共至多 32 个符号模式。

每个模式依次给出 12 个迹的区间

\[
 \operatorname{Tr}_{K/\mathbb Q}(b\xi^j)
  = 2\sum_{k\in\{1,5,11,13,17,19\}}
        \sigma_k(b)\cos(2\pi kj/42),
 \qquad 0\le j<12 .
\]

代数整数的迹必须为整数。没有整数的区间直接排除该符号模式。若各区间都只含一个整数，则以 \((\operatorname{Tr}\xi^{i+j})_{i,j=0}^{11}\) 的有理逆矩阵恢复 \(b\) 的幂基坐标，最后在 \(K\) 中精确核实 \(b^2=\Gamma\)。若区间含有多个整数，复算会要求收紧精度。由此，真实平方根不会被遗漏，所有输出交点都是用精确平方根恢复。

余数筛保留的 3244 对旧点全部通过精确复原，其中 3166 对有两个交点，78 对有唯一切点。复原记录逐条验证两条单位边并合并相同坐标，得到 \(2\cdot3166+78=6410\) 个交点与旧点对的关联。每个外点的旧接触集为所有相关旧点对的并。同一外点的任一对真实旧邻点都经过相同的遍历，所以恢复的是全量接触集。恰两接触的外点贡献 6368 个关联，恰三接触的 14 个外点贡献 42 个。 [精确复算](planar-exterior/verify-k-double-contacts.py) · [完整坐标及旧邻点](verification/k-double-contacts.json.gz) · [Kanako 回执](verification/k-double-contacts-kanako.log)

## 四点外部分支

设 \(x\in K\setminus M_3\) 至少有两个旧单位邻点。\(x\) 在 7 上方的两个素位估值均至少为 \(-3\)。若某位估值更小，所有接触单位步在该位的估值相同，在非 7 素位的估值也相同，故任意两步之比是根单位。两个不同根单位之差在 7 素位的估值至多一，无法使其向量差进入 \(M_2\)。因此 \(x\) 的外部分母必于 7 以外出现，并且 \(x\notin M_4\)。由外点锐界，\(x\) 至多有七个 \(M_3\) 单位邻点。固定一条从旧邻点到 \(x\) 的单位步 \(s_0\)，任一从 \(M_3\) 邻点到 \(x\) 的单位步与 \(s_0\) 的比必为 \(\delta^k\xi^j\)，其中 \(|k|\le6\)。 546 个精确方向即可核对局部附件边。 [分母层外的锐界](outside-layer-contact-bound.md)

在一个顶点极小的非五染四点扩张中，新增点都至少有两个旧邻点。若含有 \(M_3\) 外的新增点，至少一个新增点恰有两个旧邻点，并与其余三个新增点全相邻。否则所有新增点都至少有三个旧邻点。十四个三接触外点和所有至少三接触的 \(M_3\) 候选位之间没有单位边，十四外点彼此之间只有两条单位边，因此不能构成一个最小度至少二的非空外点子图。由此，四点扩张的外部搜索可按触及外点的全连星心穷尽。 [三接触外点的边复算](planar-three-point-closure.md)

从本目录复算。

~~~sh
python3 -B planar-exterior/verify-moser-eleven-pairs.py /path/to/input --source . --export /tmp/k-double-old.txt
python3 -B planar-exterior/export-unit-circles.py /path/to/input --source . --output /tmp/k-double-boxes.txt
c++ -std=c++17 -O3 planar-exterior/k-double-contact-sieve.cpp -o /tmp/k-double-contact-sieve
/tmp/k-double-contact-sieve /tmp/k-double-old.txt /tmp/k-double-boxes.txt /tmp/k-double-pairs.txt
python3 -B planar-exterior/verify-k-double-contacts.py /path/to/input /tmp/k-double-pairs.txt \
  --source . --cross-check verification/planar-circle-complete.json --output /tmp/k-double-contacts.json
~~~
