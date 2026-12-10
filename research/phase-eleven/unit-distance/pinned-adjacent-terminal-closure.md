# 与固定三点无边的两附件总能保留旧端点同色

固定 1693 点底图中的距离二端点 980、1006，以及[清单](verification/pinned-four-shortlist.json)中的三个独立新增点。再加入至多两个与这三个固定点均无单位边的任意平面点，仍有使两旧端点同色的五染。两个附件之间可以有单位边。

两附件独立时已有完整证书。若它们相邻，且其中一点至多有三个旧单位邻点，就先给固定三点和另一附件五染并令指定旧端点同色，再为删去的一点补色。余下两端各至少有四个旧邻点，由全平面高接触分类均位于 \(M_3\)。 [独立两附件](pinned-five-terminal-closure.md) · [独立单附件](pinned-four-terminal-closure.md) · [全平面圆心分类](planar-three-point-closure.md)

用 115 份逐边核验的底模，每份均保持两旧端同色并允许固定三点补色。在某份底模下，新增边能补色，当且仅当两端名单都非空，且两名单没有同时等于同一个单色集。检查 18,432 条四接触边，排除碰到固定三点的端点和它们的单位邻点后，有 5388 个合格位置及 18,121 条边。每条边均找到见证，最少也有 17 份。 [源码](verify-pinned-five-adjacent-terminals.py) · [原始回执](verification/pinned-five-adjacent-kanako.log) · [计数与紧边坐标](verification/pinned-five-adjacent.json)

~~~sh
python3 -B verify-pinned-five-adjacent-terminals.py /path/to/input --source . \
  --shortlist verification/pinned-four-shortlist.json \
  --models verification/pinned-four-first-colourings.json.gz \
  --models verification/pinned-four-more-colourings.json.gz \
  --output /tmp/pinned-five-adjacent.json --expect-closed
~~~
