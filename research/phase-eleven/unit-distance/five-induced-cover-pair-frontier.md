# 64 份诱导五染仅余两对未覆盖的位置

在 5426 个四旧邻起的新增位置中，64 份已逐单位边核验的真实诱导五染同时覆盖 14,718,023 对互异位置。余下恰为零起始编号 \((14,250)\) 和 \((96,402)\)。覆盖指有一份色证包含该对的两个位置，不论该对自身是否有单位边。编号来自先按旧接触数降序、再按整数坐标编码升序的全量位置清单。 [64 份色证与坐标重建](five-induced-cover-pilot.md)

记 \(S_i\) 为包含第 \(i\) 个位置的色证编号集。每个 \(S_i\) 都包含一个按集合包含极小的 \(S_{r(i)}\)，从相同的支持中保留一个原位置作代表。任意最多 \(k\) 个位置若没有共同色证，把每位 \(i\) 换作 \(r(i)\) 并去重，仍无共同色证，且代表的数目至多 \(k\)。反过来，任一代表位置组也是原位置组。因此不附加几何条件的至多 \(k\) 点共同覆盖问题可以在代表上等价求解。

64 份色证给出 4929 种不同支持，其中 1925 个极小支持恰有两对互不相交。两对代表的逆像大小分别为 \((102,10)\) 和 \((8,1)\)。在这两个逆像积内再比较原支持，各只有代表本身的那一对不交。其余原点对必有共同色证。

从本期 `unit-distance` 目录可直接重放这一步。诱导图颜色和真实单位边已经由前一试算的独立几何验证器检查。

~~~sh
python3 -B - <<'PY'
from collections import defaultdict
from gzip import decompress
import json
from runpy import run_path
from tarfile import open as open_tar

check = run_path('verify-five-shortest-cover.py')
with open_tar('verification/five-induced-cover-pilot/artifacts.tar.xz') as archive:
    bank = json.loads(decompress(archive.extractfile('result/true-coloured-coverings.json.gz').read()))
support = check['support_masks'](bank, 5426)
mapping = check['project_support'](support)
reps = check['check_projection'](mapping, support)
fibres = defaultdict(list)
for site, representative in enumerate(mapping):
    fibres[representative].append(site)

uncovered = []
for p, a in enumerate(reps):
    for b in reps[:p]:
        if not support[a] & support[b]:
            uncovered.extend(tuple(sorted((i, j))) for i in fibres[a] for j in fibres[b]
                             if not support[i] & support[j])
assert len(set(support)) == 4929 and len(reps) == 1925
assert sorted(uncovered) == [(14, 250), (96, 402)]
print(len(support) * (len(support) - 1) // 2 - len(uncovered), sorted(uncovered))
PY
~~~
