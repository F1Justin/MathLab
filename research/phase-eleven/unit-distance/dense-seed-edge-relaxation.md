# 4437 点图的独立附件松弛

对已有六染的 4437 点高接触图，删掉 6888 条新增点之间的单位边，保留 26,338 条底图内或旧新间的单位边。保留图若经证书判定无法五染，完整图的色数就是六。若保留图有五染，其同一份底图配色便使全部 2744 个高接触位置都有可用色。任意数量的彼此无单位边的新增平面点都可逐点补色，因为其余位置至多有四个旧邻点。 [完整图和六染](dense-seed-4437.md) · [全平面高接触分类](planar-three-point-closure.md)

Kanako 首次复算逐边重放了完整六染，随后用 CaDiCaL 3.0.0 求解保留图的普通五染公式。65 秒预算后有 448,071 次冲突，返回 `UNKNOWN`。 [可重建松弛公式的源码](continue-dense-seed-relaxation.py) · [原始回执和 DIMACS 摘要](verification/dense-seed-relaxation-4437/dense-relaxation-kanako.log) · [求解状态](verification/dense-seed-relaxation-4437/search-result.json)

~~~sh
python3 -B -u continue-dense-seed-relaxation.py /path/to/input --source . \
  --geometry verification/dense-seed-4437 --work /tmp/dense-seed-relaxation \
  --five-seconds 65 --try-full-seconds 20 --check-seconds 25 --drat-trim /path/to/drat-trim
~~~
