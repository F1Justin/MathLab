# 4437 点高接触扩张的六染证书

取 1693 点七边形底图 \(H\)，加入每个至少接触五个旧点的平面点。已有高接触分类把这些点全部限制在 \(M_3\)。从每个旧点沿 294 个精确单位步生成候选，合并重合点并按旧邻点数筛选，共有 2744 个不同的新增点。补齐整个点集上的全部实际单位边，得到 4437 点、33,226 边。底图有 10,182 边，旧新之间有 16,156 边，新增点之间有 6888 边。 [底图坐标配方](finite-seed-amalgams.md) · [全平面接触分类](planar-three-point-closure.md) · [完整坐标与边](verification/dense-seed-4437/geometry.json.gz)

CaDiCaL 3.0.0 在 97 次冲突后返回六染。重建得到的 33,226 条真实单位边逐条满足异色，给出色数上界六。全图包含已证五色的底图，故实际色数为五或六。对同一图的普通五染公式限时 82 秒，574,065 次冲突后返回 `UNKNOWN`。 [六染色号](verification/dense-seed-4437/witness-6.txt) · [原始回执及两份 CNF 摘要](verification/dense-seed-4437/dense-seed-kanako.log) · [结果](verification/dense-seed-4437/search-result.json)

回放使用固定底图坐标重新生成整个点集，并逐边核对色号。候选点先按旧邻点数降序排列，同度数按精确坐标编码排序。坐标文件按同一顺序保存。

~~~sh
replay_dir=$(mktemp -d /tmp/mathlab-dense-seed-4437.XXXXXXXX)
cp verification/dense-seed-4437/geometry.json.gz verification/dense-seed-4437/witness-6.txt "$replay_dir"
python3 -B search-dense-seed-attachments.py /path/to/input --source . \
  --work "$replay_dir" --mode replay
~~~
