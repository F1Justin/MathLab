# 含模外点的六个两接触位置

设 \(H\) 为 [1693 点七边形底图](finite-seed-amalgams.md)，\(K=\mathbb Q(e^{i\pi/21})\)。取 \(T\subset K\setminus H\)，\(|T|=6\)，每点到 \(H\) 至少有两条单位边。如果至少有一点在 \(M_3\) 外，则 \(H\cup T\) 恰需五色。

**证明。** 下界由 \(H\) 给出。由[五点定理](planar-five-point-closure.md)，若某个新增点总度小于五，删去该点后可五染，再补回即可。设六点的总度都至少为五。

按[模外点剥除及真边核验](planar-five-point-reduction.md#外点剥除)，从 \(K\) 的 38,059 个至少有两个旧邻点的位置出发，模内位置全部保留，对模外位置反复删除总剩余度低于五的点。在合格六点组中，其余五个新增点始终为每个点提供足够的度数，因此首次删除任何组内点均不可能。剩余模外位置为 1168 个两旧邻点位和 8 个三旧邻点位。

以组中编号最小的模外点为根。已选集合为 \(A\)，剩余名额为 \(s=6-|A|\)，记
\[
             d_A(v)=5-d_H(v)-|N(v)\cap A|
\]
为已选点 \(v\) 的度数差额。若某处差额大于 \(s\)，无补全方案。差额恰为 \(s>0\) 的点必须邻接全部余下各点。若有正差额，任选这样的点 \(v\)，在允许的新邻点中枚举 \(d_A(v)\) 元子集加入 \(A\)，只取不违反根的编号和上述强制邻接条件的子集。任何合格目标组在这一层都至少包含一个所枚举的子集。选差额补法最少的点分枝只改变顺序。每个根下按已选集合去重。

若差额全部非正而仍有名额，前一轮[五点归约](planar-five-point-reduction.md#按未满足的度数补点)表明此时恰好选了五点。枚举所有已选点的外邻点，并加入所有 2744 个至少有五个旧邻点的位置，后者容许第六点单独成分量。每组最后核对真实单位边及所有度数，再在 984 份底图五染上递归试色，逐点求允许颜色的底色位集交。

最终核实的合格六点组正好如下。

| 模外点数 | 新增图含孤立点 | 新增图无孤立点 |
| ---: | ---: | ---: |
| 3 | 19,160 | 88 |
| 6 | 0 | 182 |

共 19,430 组，均能五染。其中 19,474 个六点搜索状态里另有 44 个因度数不足剔除。∎

**全平面推论。** 由[唯一低接触点定理](six-one-centre.md)，若六个平面点给出非五染扩张，它们都属于 \(K\)，且各有至少两个旧邻点。因而六点必须全部来自 \(M_3\) 内的 [31,677 个位置](local-four-star-centres.md)。

[六点核验](planar-exterior/verify-six-exterior-attachments.py) · [共享几何核验](planar-exterior/verify-five-exterior-attachments.py) · [计数](verification/six-exterior.json) · [Kanako 回执](verification/six-exterior-kanako.log)

从本目录使用[三份固定种子坐标](finite-seed-amalgams.md#复算)运行。

~~~sh
src=$PWD
work=$(mktemp -d)
cd "$work"
bash "$src/run-six-exterior.sh" "$src" /path/to/seed-input
cmp "$src/verification/six-exterior.json" result.json
~~~
