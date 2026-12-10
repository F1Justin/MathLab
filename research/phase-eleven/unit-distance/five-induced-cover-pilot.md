# 四旧邻候选的诱导图五染覆盖试算

固定 1693 点单位距离图 \(H\)，取 \(M_3\) 内至少有四个旧单位邻点的 5426 个新增位置为 \(P\)。完整几何图 \(H\cup P\) 有 7119 点、55,498 条实际单位边。Kanako 已独立复算 64 个诱导子图的普通五染，其中最大子图有 6199 点。试算同时逐一验证 24 个专门挑出的五点扩张，各有 1698 点和 10,224 至 10,236 条单位边。这 24 个扩张均恰需五色。搜索达到 24 次试验的上限，覆盖选择问题的终态为 `OPEN`。 [搜索回执](verification/five-induced-cover-pilot/selection-result.json) · [逐图复算](verification/five-induced-cover-pilot/independent-replay.json) · [原始日志](verification/five-induced-cover-pilot/kanako.log)

## 覆盖判据

任意至多四点的平面扩张都可五染。若恰五点的扩张不能五染，则每个新增点总度至少五，且由四旧邻归约，五点全在 \(P\) 中。对每个候选位 \(i\) 设选择变量 \(x_i\)。恰选四旧邻的点 \(i\) 若被选，至少一个实际新增单位邻点也被选。因此对每个恰四旧邻的位置加入

\[
\neg x_i\,\lor\!\bigvee_{j\in N(i)\cap P} x_j.
\]

对每个已逐边核验五染的诱导子图 \(H\cup C\)，\(C\subseteq P\)，再加入 \(\bigvee_{i\in P\setminus C} x_i\)。五点若全落在 \(C\) 中，可直接限制该五染。任取一组这类覆盖子句，若连同恰选五个及上述邻点条件有不可满足证书，就排除了所有平面五点反例。同时满足全部覆盖子句的点组未在当前色证库中覆盖，仍须在实际诱导图上求普通五染。 [四点定理](planar-four-point-closure.md) · [四旧邻归约](five-point-four-old-reduction.md)

恰选五个使用前缀阈值变量 \(p_{i,j}\)，含义为前 \(i\) 位中至少选 \(j\) 位。用双向子句实现 \(p_{i,j}\iff p_{i-1,j}\lor(x_i\land p_{i-1,j-1})\)，终端取 \(p_{|P|,5}\) 真、\(p_{|P|,6}\) 假。覆盖子句按核验过的位序重建，因此独立复算不依赖求解器内部的辅助变量编号。若启动静态证明分支，复算器还按档案中保存的色证编号重建选择公式，逐字节与实际 DIMACS 比对后验证 DRAT。

## 已核验的试算

初始 40 份底图五染分别沿真实边贪心扩张，得到 40 个不同的诱导五染。每轮从当前覆盖不足处选出五个满足总度条件的位置，再对其实际单位图求五染。24 轮都找到五染，每个见证继续贪心扩张并补进色证库。全部候选来自贪心选择，静态选择公式和 DRAT 分支本次均未进入。64 份见证的诱导子图均有 6081 至 6199 点，完整 7119 点图和全部五点扩张的色数判定仍开放。

独立复算从三个固定输入及种子拼接配方重建 \(H\)，在 \(\mathbb Z[X]/(\Phi_{42})\) 中生成 294 个 \(M_3\) 单位步。用整元组平移统计四旧邻位置，再按步重新恢复所有单位边。每份覆盖见证均逐边复核。候选坐标、单位边、普通五染公式和色证也逐项与重建结果比对。保护进程、搜索进程、复算进程均正常退出。全图坐标和边的几何摘要为 `34aaf095ad7eddb01e0b93318720b38d91bac65771537ea120dff1d43f4fd7e2`。 [种子坐标与固定输入](finite-seed-amalgams.md) · [搜索源码](search-five-induced-cover.py) · [独立复算器](verify-five-induced-cover.py)

## 复算

档案保存 64 份覆盖见证、24 份真实图坐标和边及其原始五染公式与配色，以及实际启动脚本和原始日志。档案 SHA-256 为 `2cf7fbe7b5c932fcb702d583cc0889d5017a307c893a982a0954927afcd72858`。复算仅需 Python 标准库和固定输入 `G440.k21`、`G442.k21`、`G449.k21`。 [完整档案](verification/five-induced-cover-pilot/artifacts.tar.xz)

~~~sh
replay=$(mktemp -d)
tar -xJf verification/five-induced-cover-pilot/artifacts.tar.xz -C "$replay"
python3 -B -u verify-five-induced-cover.py /path/to/seed-input --source . \
  --work "$replay/result" --output "$replay/replay.json"
cmp "$replay/result/independent-replay.json" "$replay/replay.json"
~~~
