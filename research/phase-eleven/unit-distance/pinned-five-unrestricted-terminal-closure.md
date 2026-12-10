# 固定三点再加任意两点仍允许指定旧端点同色

设 \(H\) 为 1693 点七边形底图，\(F\) 为清单中的三个独立新增点。给 \(H\cup F\) 再加任意至多两个平面点，所得单位距离图都有使旧端点 980、1006 同色的五染。这两个旧端点相距二。新添的两点可彼此相邻，也可与 \(F\) 中任意点相邻。 [固定三点和端点坐标](verification/pinned-four-shortlist.json)

记 \(r(x)\) 为点 \(x\) 在 \(H\cup F\) 中的单位邻点数。只加一点时，若 \(r(x)\le4\)，先给 \(H\cup F\) 染色，再用剩余色补入 \(x\)。与 \(F\) 无边的情形已有证书，剩下核验 \(r(x)\ge5\) 且与 \(F\) 至少有一边的情形。单点结论成立后，若两个附件中有一个总度至多四，删掉它，用单点结论给其余点染色，再补回删去的一点。因此相邻两附件各须有 \(r\ge4\)，不相邻两附件各须有 \(r\ge5\)。当两附件都与 \(F\) 无边时，独立与相邻两种情形已有完整证书。 [固定三点与单附件](pinned-four-terminal-closure.md) · [无固定接触的两附件](pinned-adjacent-terminal-closure.md)

候选点若有 \(r\ge4\)，它至少有三个在 \(K=\mathbb Q(\xi_{42})\) 中的不同单位邻点。三个邻点同在一个圆上，因而不共线。等距离方程相减得到一个可逆的二元线性方程组，圆心属于 \(K\)。若有至少两个 \(H\) 邻点，应用两接触全集。其 31,677 个 \(M_3\) 位置中，只需检查旧度至少四的点，以及与 \(F\) 有单位边且有旧邻点的点。后者由 294 个完整的 \(M_3\) 单位方向生成。对 \(K\setminus M_3\) 的全部 6382 个位置，用精确范数核实与 \(F\) 的边。若只接触一个 \(H\) 点，候选点必须同时接触 \(F\) 中三点，从前两点的圆交求出并以第三点复核。没有旧邻点时 \(r\le3\)。这套清单共有 5443 个满足 \(r\ge4\) 的位置，全部在 \(M_3\)。 [两接触全集](double-contact-field-classification.md) · [局部方向与计数](local-four-star-centres.md)

证书使用 115 份底图五染。逐边核对每份底模的 10,182 条单位边，并确认两指定端点同色，\(F\) 的三个初始可用名单均非空。在每份底模下，候选点的初始名单由其 \(H\) 邻点决定。对单点枚举一个可用色，对点对枚举两个可用色，并在有单位边时要求两色不同。再从 \(F\) 的每份名单删去其附件邻点的颜色。由于 \(F\) 独立，三个剩余名单均非空就足以完成五染。整数位集把同一个颜色选择对 115 份底模的测试合在一起。

与 \(F\) 有边的候选中，核完 35 个单附件、375 个相邻点对和 95,528 个不相邻点对，每个都有至少一份底模可以完成五染。结合无固定接触分支和删点补色，得到所述任意两附件结论。 [复算源码](planar-exterior/verify-pinned-five-touching-terminals.py) · [原始回执](verification/pinned-five-touching-kanako.log) · [完整计数](verification/pinned-five-touching.json)

~~~sh
python3 -B planar-exterior/verify-pinned-five-touching-terminals.py /path/to/input \
  verification/k-double-contacts.json.gz --source . \
  --shortlist verification/pinned-four-shortlist.json \
  --models verification/pinned-four-first-colourings.json.gz \
  --models verification/pinned-four-more-colourings.json.gz \
  --output /tmp/pinned-five-touching.json --gap-limit 0 --expect-closed
~~~
