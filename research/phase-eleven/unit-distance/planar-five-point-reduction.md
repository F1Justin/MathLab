# 全平面五点扩张缩到第三分母层

**定理。** 设 \(H\) 为 1693 点七边形底图。若给 \(H\) 添加至多五个任意平面点得到非五染图，则五个新增点都在 \(M_3\)，且各至少有两个 \(H\) 单位邻点。因此只需在 31,677 个精确局部位置中寻找非五染的五点扩张。

关于包含关系极小的反例恰加入五个点，每个新增点总度至少五。七点数域归约说明五点均属于 \(K\)。一旧邻情形已经闭合，故五点来自数域中的两接触全集。其中 31,677 个局部位置在 \(M_3\)，6382 个外部位置在 \(K\setminus M_3\)。 [四点定理](planar-four-point-closure.md) · [七点数域归约](seven-outside-moser-reduction.md) · [一旧邻情形](five-point-single-old-closure.md) · [两接触全集](double-contact-field-classification.md)

## 外点剥除

记候选位 \(v\) 的旧单位邻点数为 \(d_H(v)\)，它至少需要 \(\max(0,5-d_H(v))\) 个新增邻点。把 \(M_3\) 内的位置全部保留，重复剥去剩余邻点数低于该阈值的外点。若一个五元组中每点的总度都至少为五，其余四点在剥除过程中始终为每个外点提供足够邻点，所以其中的外点都能保留。

外点与全体候选位的真实单位边由独立的剩余计算重建。将 \(\xi\) 约化到 \(\mathbb F_{2^{31}-1}\) 的 42 阶元素及其逆元，将两个相应坐标差相乘。只有能给出 \(343^2\) 的剩余乘积才保留。遇到分母在该域不可逆则保留点对，再直接用整数环范数核实。7431 个候选对全部是单位边，其中外外 6893 条、混合 538 条。剥除后剩 1168 个两旧邻外点和 8 个三旧邻外点。 [剩余筛源码](planar-exterior/exterior-contact-edge-sieve.cpp)

## 按未满足的度数补点

含外点的合格新增连通分量必须占满五个位置。若只占至多四个，它的每个点仍须达到总度五，因为与其它新增分量没有边。三点与四点的外部几何排除了这种小分量。一点或两点的外部分量也无法给外点提供足够邻点。 [三点外部几何](planar-three-point-closure.md) · [四点外部几何](planar-four-point-reduction.md)

以候选中编号最小的外点为根，每次在一个未满足度数的点处，枚举足量的未知单位邻点，选择量按该点尚缺的邻点数决定。若某点所缺恰等于所有剩余空位数，则剩余各点都必须与它相邻。若所缺超过剩余空位数，则排除该分枝。每个完整构型的局部邻点选择必至少包含一次所枚举的组合，所以归约没有遗漏。在已选集合内去重，并逐点核实总度。

复算访问 1176 个根、11 个三点状态、642 个四点状态及 21 个五点状态。恰有七个五元组满足总度条件，每组有三个外点与两个局部点。对 984 份真底图五染逐一核对底图单位边后，用五点名单分枝为每组给出正向五染。因此最小反例的五点都在 \(M_3\)。 [精确几何与名单复算](planar-exterior/verify-five-exterior-attachments.py) · [Kanako 原始记录](verification/five-exterior-attachments-kanako.log) · [计数](verification/five-exterior-attachments.json)

~~~sh
c++ -std=c++17 -O3 planar-exterior/exterior-contact-edge-sieve.cpp -o /tmp/exterior-contact-edge-sieve
python3 -B planar-exterior/verify-five-exterior-attachments.py /path/to/input \
  verification/k-double-contacts.json.gz --source . --export /tmp/five-exterior-images.txt
/tmp/exterior-contact-edge-sieve /tmp/five-exterior-images.txt /tmp/five-exterior-edges.txt
python3 -B planar-exterior/verify-five-exterior-attachments.py /path/to/input \
  verification/k-double-contacts.json.gz --source . --edges /tmp/five-exterior-edges.txt \
  --output /tmp/five-exterior-attachments.json --gap-limit 0 --expect-closed
~~~
