# 固定三点之后的任意独立第四点仍允许旧端点同色

令 \(H\) 为 1693 点底图，取编号 980、1006 的两个距离二旧端点，固定[坐标表](verification/pinned-four-shortlist.json)中的三个互不相邻新增点。再加入任意一个与这三点都无单位边的平面点，所得图有保持这对旧端点同色的五染。

在已经逐边复核的 984 份底图五染中，恰有一份同时使旧端点同色并能给固定三点补色。对于任意独立第四点，若它至多有四个旧邻点，这份配色仍可补入该点。若有至少五个旧邻点，由外部圆心分类可知它在 \(M_3\) 中。重建所有至少五接触的位置，先排除三个固定点和它们的单位邻点，再留下旧邻点占尽上述五染颜色的位置，恰有 285 个。 [外部圆心分类](planar-three-point-closure.md#两种完整外心清单)

第一次求解给出 30 份正向配色。扩充求解给出 116 份，两批合计有 114 份不同底图五染。独立验证器重建底图及其 10,182 条实际单位边，逐边核对这 114 份色字，检查旧端点同色和固定三点可补色，再用全部正向见证扫描同一份 285 点清单。每个位置都找到可扩张的共同底模。第四点和固定三点独立，所以各点的可用名单可以独立取色。 [首次求解](verification/pinned-four-kanako.log) · [扩充求解](verification/pinned-four-full-kanako.log) · [无求解器复算](verification/pinned-four-coverage-kanako.log)

同一底图的五个独立新增位另用两版 CaDiCaL 作选择器试探。两次均在挑选候选集的阶段达到时限，该规模仍待判定。 [第一次试探](verification/independent-five-cegis-kanako.log) · [第二次试探](verification/independent-five-cegis-cd195-kanako.log)

~~~sh
python3 -B verify-pinned-four-terminal-colourings.py /path/to/input --source . \
  --shortlist verification/pinned-four-shortlist.json \
  --models verification/pinned-four-first-colourings.json.gz \
  --models verification/pinned-four-more-colourings.json.gz \
  --output /tmp/pinned-four-coverage.json --expect-closed
~~~
