# 两个高接触四点组均可再加任意平面点

设 \(H\) 为[1693 点七边形底图](finite-seed-amalgams.md)，取 \(\xi=e^{i\pi/21}\)。表中各行为 \(7p_i\) 按 \(1,\xi,\ldots,\xi^{11}\) 展开的整数系数，最后一栏为 \(p_i\) 在 \(H\) 中的单位邻点数。

| \(i\) | \(7p_i\) | 旧邻点数 |
| ---: | --- | ---: |
| 0 | \((0,-2,3,-2,4,1,4,1,4,-2,-4,-2)\) | 14 |
| 1 | \((-4,-5,2,4,3,-4,-4,-4,4,2,2,-4)\) | 12 |
| 2 | \((0,-2,3,-2,4,1,-3,1,4,-2,-4,-2)\) | 12 |
| 3 | \((0,5,3,-2,-3,-6,4,1,-3,-2,-4,-2)\) | 11 |
| 40 | \((-1,-1,8,3,2,-2,-5,5,4,-1,-6,-6)\) | 9 |

**定理。** 对 \(t\in\{3,40\}\) 和任意 \(z\in\mathbb C\)，点集
\[
                H\cup\{p_0,p_1,p_2,p_t,z\}
\]
的诱导单位距离图恰需五色。配色可以随 \(t,z\) 变化。

**证明。** 记四点集为 \(Q_t\)。\(Q_3\) 内仅有单位边 \(p_0p_2\)，\(Q_{40}\) 内另有一条 \(p_2p_{40}\)。若 \(z\) 已在 \(H\cup Q_t\) 中，直接用[任意四点定理](planar-four-point-closure.md)。若 \(z\) 的旧邻点至多三个，则用[低接触五点定理](five-point-four-old-reduction.md)。

其余的 \(z\) 全在 \(M_3=(1-\xi^6)^{-3}\mathbb Z[\xi]\) 中，因为[全平面外心清单](planar-three-point-closure.md)中 \(M_3\) 外的十四个三重或更高接触点都恰有三个旧邻点。用 \(M_3\) 中全部 294 个单位步从每个旧点出发，删去旧点后保留出现至少四次的位置，得 5426 个点。按旧邻点数降序、再按底数 \(2^{40}\) 的坐标编码升序，从零开始编号，表中的 \(i\) 即该编号。编码使用乘以 \(343\) 的坐标，表内各系数乘 \(49\) 后与档案逐项相等。所有旧点和这些位置构成的诱导图共 7119 点、55,498 条单位边。

对一份诱导五染，要求它覆盖全部 \(H\)，其余已染位置组成 \(A_j\)。对每个 \(i\) 记 \(S_i=\{j:i\in A_j\}\)。第五点 \(p_i\) 与 \(Q_t\) 的共同见证恰为
\[
                  S_0\cap S_1\cap S_2\cap S_t\cap S_i.
\]
只要交集非空，限制该份五染就保留所有实际单位边的异色条件，包括第五点与四点之间的边。

[上一批 122 份色证](five-minimal-cover.md)对两个四点组分别留下 20 和 28 个空交集。对这 48 组分别重建全部 1698 个点和 10,237 至 10,242 条实际单位边，获得并核验每组的普通五染。逐次加入 21 份伸展后的诱导五染，其余 27 组在轮到时可直接限制已有见证。对最终的 143 份诱导五染全部逐边重验，再取上述交集。两个四点组各有 5422 个第五点，其中 2682 个恰有四个旧邻点，2740 个至少有五个旧邻点。各有 60 个与四点组至少一处相邻，5362 个与四点组完全不相邻。每个交集均非空。下界由 \(H\) 中包含的 \(G_{449}\) 给出。∎

[独立复算](verification/five-fixed-prefix/independent-replay.json) · [搜索结果](verification/five-fixed-prefix/fixed-prefix-result.json) · [原始回执](verification/five-fixed-prefix/kanako.log) · [搜索程序](search-five-fixed-prefix.py) · [验证程序](verify-five-fixed-prefix.py)

## 复算

[证书档案](verification/five-fixed-prefix/artifacts.tar.xz)保留 143 份诱导五染、完整位置清单、两组覆盖索引、48 组实际几何和五染公式与配色、运行脚本与日志。SHA-256 为 `8535b72c6ab7008850184e98f78f041bd7059dfab203f3733dc1ffba68837959`。独立复算只需 Python 标准库和[三份种子输入](finite-seed-amalgams.md#复算)。

~~~sh
replay=$(mktemp -d)
tar -xJf verification/five-fixed-prefix/artifacts.tar.xz -C "$replay"
python3 -B -u verify-five-fixed-prefix.py /path/to/seed-input --source . \
  --work "$replay/result" --output "$replay/replay.json"
cmp verification/five-fixed-prefix/independent-replay.json "$replay/replay.json"
~~~
