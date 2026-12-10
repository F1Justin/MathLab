# 固定三点再加任意两个独立点仍允许旧端点同色

令 \(H\) 为 1693 点七边形底图，指定编号 980、1006 的两个距离二旧端点，固定[清单](verification/pinned-four-shortlist.json)中的三个独立新增点。若再加入任意至多两个平面点，且这两个点彼此以及与固定三点都无单位边，则扩张仍有保持两个旧端点同色的五染。因此这份固定三点组件接入任意两个独立附件后，仍无法强制这对长度二端点异色。

原 984 份底模中，只有一份既把两端染成同色，又能给固定三点补色。把它与前次求解取得的 114 份不同专用底模合并，按颜色重标归一后得到 115 份。逐边核对 10,182 条底图单位边，并验证每份配色都保持指定端点同色、三份固定名单均非空。 [固定三点与单点扩张](pinned-four-terminal-closure.md)

若一个新附件至多有四个旧邻点，它对任何一份底图五染都有可用色，可以在另一个附件确定后独立补入。因而只需对至少五个旧邻点的位置比较共同底模。全平面圆心分类把这类位置全部限制在 \(M_3\)，又排除固定三点及其单位邻点，剩下 2717 个位置。 [全平面高接触分类](planar-three-point-closure.md)

对每个位置，用 115 位整数记其可用名单非空的底模。第一次反向位列搜索计算哪些点对会完全阻断全部底模，零个候选通过，所以没有进入五染求解。另一份复算直接遍历 3,682,947 对真实独立位置，两点位集的交全部非空。单点最少有 39 份支持，独立点对最少有 14 份支持，计数中保留了一对取得后者的坐标。两附件不相邻，所以同一底模下可独立取色。 [反向位列原始回执](verification/pinned-five-kanako.log) · [独立逐对回执](verification/pinned-five-replay-kanako.log) · [计数与坐标](verification/pinned-five-coverage.json)

~~~sh
python3 -B verify-pinned-five-terminal-colourings.py /path/to/input --source . \
  --shortlist verification/pinned-four-shortlist.json \
  --models verification/pinned-four-first-colourings.json.gz \
  --models verification/pinned-four-more-colourings.json.gz \
  --output /tmp/pinned-five-coverage.json --expect-closed
~~~
