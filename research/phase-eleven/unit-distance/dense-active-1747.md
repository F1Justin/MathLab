# 1747 点活动子图恰需五色

把 4437 点高接触图的增量搜索中选取的 54 个位置全部加入底图，保留所有真实单位边，得到 1747 点、10,693 边。其中底图内 10,182 边、旧新间 502 边、新增点之间 9 边。取前阶段逐边核验的六份底图五染作初始相位候选，选到一份只有 10 条冲突边的相位。CaDiCaL 3.0.0 在 502 次冲突后找到真五染，所有 10,693 条单位边逐条核对。该图包含五色底图，故恰需五色。 [活动位置清单](verification/dense-seed-incremental-4437/active-sites.json) · [准确坐标](verification/dense-active-1747/geometry.json.gz) · [五染](verification/dense-active-1747/witness-5.txt) · [原始回执](verification/dense-active-1747/dense-active-induced-kanako.log)

可在第十一期 `unit-distance` 目录中直接回放真五染。程序用精确坐标恢复单位边，再核对证书中的每个色号。

~~~sh
python3 -B - <<'PY'
import gzip
import json
from pathlib import Path
from runpy import run_path
import sys

sys.path.insert(0, str(Path.cwd()))
seed = run_path('verify-seed-amalgams.py')
data = Path('verification/dense-active-1747')
raw = json.loads(gzip.decompress((data/'geometry.json.gz').read_bytes()))
points = [tuple(x) for x in raw['points']]
edges = seed['edge_set'](points, 3, 3)
assert edges == {tuple(edge) for edge in raw['edges']}
seed['check_colours']((data/'witness-5.txt').read_text().strip(), len(points), edges)
PY
~~~

重新搜索使用相同的活动位置、由已核验六染限制得到的上界，以及五染阶段的软相位。

~~~sh
python3 -B -u continue-dense-active-subgraph.py /path/to/input --source . \
  --geometry verification/dense-seed-4437 --snapshot verification/dense-seed-incremental-4437 \
  --work /tmp/dense-active-1747 --count 54 --variant induced --five-seconds 92 \
  --drat-trim /path/to/drat-trim
~~~
