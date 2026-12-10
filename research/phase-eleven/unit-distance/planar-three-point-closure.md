# 1693 点底图的任意平面三点扩张恰需五色

令 \(H\) 为[1693 点单位距离拼接](finite-seed-amalgams.md)，令 \(O=\mathbb Z[\xi]\)、\(\xi=e^{i\pi/21}\)、\(M_h=(1-\xi^6)^{-h}O\)。底图在 \(M_2\) 内。

**定理。** 任取至多三个平面点加入 \(H\)，所得诱导单位距离图恰需五色。对 \(H\) 中任意一对相距二的旧端点，扩张图始终有一份使两端同色的五染，以及一份使两端异色的五染。若只加至多两点，则 \(H\) 中任意一对不同旧点都可在某份扩张图五染中异色。

## 化到三接触

已有的局部化模定理已经处理全部新增点在 \(M_3\) 内的情形。对剩余情形，取新增点集合关于包含关系极小的反例。对普通五染或指定的旧端点关系，若有一个新增点的总度至多四，可删去该点，在较小的图中实现原要求，再补上一个未被邻点用到的颜色。因此极小反例的每个新增点总度至少五。它至多邻接两个新增点，至少需要三个旧邻点。[普通三点](three-point-extension-closure.md) · [旧端点三点](three-old-terminals-complete.md) · [两点任意旧端点异色](old-pair-disconnected-double.md)

下列两个独立枚举都给出同一份清单。\(M_3\) 外恰有十四个平面点达到三个 \(H\) 单位邻点，每个恰有三个。任何出现在极小反例中的外点因此必须邻接另外两个新增点。精确核对得到，十四个外点之间共有两条单位边，并且它们与 \(M_3\) 中 11,832 个有至少三个旧邻点的候选位之间没有单位边。三个新增点若混用内外候选，外点达不到要求的新增度。若三个都在外，新增点连成三角形才可能都达要求，而整个十四点集只有两条边。至多两个新增点的极小反例已有至少四个旧邻点的要求。故不存在含外点的极小反例。色数下界来自 \(H\) 中已证五色的 \(G_{449}\)。[配色归约回执](verification/exterior-triple-colouring-replay-kanako.log) · [候选边数据](verification/exterior-triple-colouring.json)

## 两种完整外心清单

若外点有三个单位邻点，则三点不共线，外心坐标属于 \(\mathbb Q(\xi)\)。[外层接触定理](outside-layer-contact-bound.md)还给出其中一对旧邻点的弦长。它们或相距二，或两条半径之比为 \(t=\delta^e\xi^j\) 或其逆元，其中 \(e=1,2\) 且 \(0\le j<42\)。后者是因为在连续五个转动位置选三个位置，必有两者的转动指数之差为一或二。枚举旧点对时，先将平方弦长在一个含 42 阶单位根的素域中作必要条件筛选，再在十二维整系数展开中检验准确平方弦长。对匹配的 \(a,b,t\)，检查 \(a+(b-a)/(1-t)\) 与它关于弦中点的反射。距二的旧对只需检查中点。每个候选的旧邻点表再逐条用精确平方模长给出。弦长有 84 个精确值，命中 67,073 对旧点，另有 237 对直径端点。[弦长验证器](planar-exterior/verify-exterior-contact-arcs.py) · [精确清单](verification/planar-circle-arcs.json)

另一枚举从全部旧点对的单位圆交点出发。先生成全部 \(M_3\) 内有至少两个旧邻点的圆心。若旧点对 \(p,q\) 有一个交点 \(z\in M_3\)，另一个为 \(p+q-z\in M_3\)，可整对排除。对剩余点对，用整数外舍入把两个交点放入边长 \(1/2048\) 的方格。坐标区间由 Machin 公式与正弦、余弦的有理级数给出。任一有三个旧邻点的外心所在格，必同时保存三对旧点。把这三对视为图中的三角形，用对应旧点在 \(\mathbb Q(\xi)\) 内算外心，检验到旧点的平方模长恰为一，并补查实际全部接触点。只在成功求得一对的实际交点后才全局去重该旧点对。两份程序产生的十四个十二维有理坐标及各自的旧邻点编号逐项一致。[方格验证器](planar-exterior/unit-circle-cover.cpp) · [外心精确复算](planar-exterior/finish-unit-circle-cover.py) · [第二份清单](verification/planar-circle-complete.json)

为核对混合单位边，固定外点 \(x\) 的一条到旧点 \(a\in H\) 的单位向量。\(x\) 有至少三个旧邻点，故两个七处分母估值均至少为 \(-2\)。否则所有旧接触向量在七处的指数相同，外部分母在非七素位的剩余约束只容许至多两个方向。任何另一个到 \(M_3\) 点 \(b\) 的单位向量与 \(x-a\) 在非七素位估值相同，七处的估值差绝对值至多五。因此只需尝试 \(b=x-(x-a)\delta^k\xi^j\)，其中 \(-5\le k\le5\)、\(0\le j<42\)。对外点间的 91 对，则直接检验平方模长。[有限扩张复算](planar-exterior/verify-exterior-triple-colouring.py)

## 复算

种子文件及固定摘要见[底图复算](finite-seed-amalgams.md#复算)。在本目录下将变量 seeds 设为含三个种子文件的目录。

~~~sh
python3 -B planar-exterior/export-unit-circles.py "$seeds" --source . --output /tmp/planar-circles.txt
g++ -std=c++17 -O3 -Wall -Wextra planar-exterior/unit-circle-cover.cpp -o /tmp/unit-circle-cover
/tmp/unit-circle-cover /tmp/planar-circles.txt /tmp/unresolved-circle-cells.txt 3
python3 -B planar-exterior/finish-unit-circle-cover.py "$seeds" /tmp/unresolved-circle-cells.txt --source . --output /tmp/planar-circle-complete.json
python3 -B planar-exterior/verify-exterior-contact-arcs.py "$seeds" --source . --output /tmp/planar-circle-arcs.json
python3 -B planar-exterior/verify-exterior-triple-colouring.py "$seeds" /tmp/planar-circle-complete.json --source . --cross-check /tmp/planar-circle-arcs.json --output /tmp/exterior-triple-colouring.json --expect-closed
~~~
