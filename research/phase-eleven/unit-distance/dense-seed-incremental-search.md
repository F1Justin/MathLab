# 4437 点图的增量中心搜索止于 54 个活动位置

从 1693 点底图的真五染出发，只加入当前旧染无法补色的高接触位置。初始六个位置按它们在 984 份底图五染上的阻断集合贪心选取。若当前保留图可五染，逐边核对底图，并从这次配色用尽五色的中心中再选至多八个。整个搜索只取底图内边与旧新之间的单位边。 [独立附件松弛](dense-seed-edge-relaxation.md)

在前六轮，求解器分别给出活动位置数为 6、14、22、30、38、46 的实际松弛五染。找到的最好底模在全部 2744 个位置中仍有 230 个无法补色。第七轮的 54 个活动位置在累计 427,139 次冲突后返回 `UNKNOWN`。已保存全部活动位置的精确编号和六份新取得的底图五染。 [增量入口](continue-dense-seed-incremental.py) · [原始守卫回执](verification/dense-seed-incremental-4437/dense-incremental-kanako.log) · [活动位置](verification/dense-seed-incremental-4437/active-sites.json) · [新增底图配色](verification/dense-seed-incremental-4437/new-bottom-five.json.gz) · [逐轮结果](verification/dense-seed-incremental-4437/incremental-result.json)

~~~sh
python3 -B -u continue-dense-seed-incremental.py /path/to/input --source . \
  --geometry verification/dense-seed-4437 --work /tmp/dense-seed-incremental \
  --seconds 80 --step-seconds 18 --batch 8 --drat-trim /path/to/drat-trim
~~~
