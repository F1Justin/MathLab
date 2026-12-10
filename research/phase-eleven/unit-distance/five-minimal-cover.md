# 具有五个删点色证的恰五点扩张

固定 1693 点底图 \(H\)，从至少四旧邻的 5426 个位置选择恰五点，要求每个新增点在实际单位图中的总度至少五。在 90 份初始诱导五染中选出的第一批候选，及随后用增补库选出的候选，共有八个。每组均没有一份共同色证，但五个删去一点的子集各有一份。八个 1698 点的实际图有 10,233 至 10,243 条单位边，普通五染证书全部逐边核验。 [起始色证库](five-shortest-cover.md) · [独立复算](verification/five-minimal-cover/independent-replay.json) · [原始回执](verification/five-minimal-cover/kanako.log)

对每份诱导五染省去的位置集 \(B_j\)，要求所选组 \(T\) 击中 \(B_j\)。此时 \(T\setminus\{v\}\) 被该色证覆盖，当且仅当 \(T\cap B_j=\{v\}\)。因此对每个省略列引入门变量 \(y_j\)，令 \(y_j\) 真推出 \(T\) 至多选中该列一位。再对每个可能被选的位置 \(i\) 加入

\[
\neg x_i\,\lor\!\bigvee_{j:i\in B_j} y_j.
\]

所有击中子句都成立时，这组条件恰好要求每个选中点有一个独占击中的省略列。若 \(B_a\subseteq B_b\)，击中 \(B_a\) 已保证击中 \(B_b\)。在这种可行组选中，若 \(B_b\) 只含一个选中点，则 \(B_a\) 也只含该点。因此省略列可以按包含删去非极小的列，两个条件都保持等价。每个四旧邻位置的总度条件则单独用实际新增单位边核对。即使筛选公式获不可满足证书，其结论也限于具有这五份删点见证的候选组。 [五点几何归约](five-point-four-old-reduction.md) · [搜索源码](search-five-minimal-cover.py) · [独立验证器](verify-five-minimal-cover.py)

每份新找到的实际五染分别贪心补成四份诱导五染，32 份扩张全部保存且独立逐边核验。每轮选一份加入主库，按替代既有省略列的数目、覆盖点数和已有色证中稀有位置的覆盖依次排序，主库增至 98 份。搜索达到八次候选上限。八个候选的普通五染已经确定，仍无六色见证。 [搜索状态](verification/five-minimal-cover/minimal-cover-result.json)

## 固定四点的下一处有限余项

首六案包含共同四点 \(Q=(0,1,2,3)\)。将 32 份新扩张全部纳入并按位置集去重，得到 122 份已核验的诱导五染，其中 27 份包含 \(Q\)。在 5422 个可作第五点的位置中，只有下列 20 个位置没有和 \(Q\) 同时落入一份色证。它们均有至少五个旧单位邻点。每一处缺口至少还有一个删点四元组也无共同色证，因此该固定四点下的全部位置都已离开上述具有五份删点见证的筛选范围。以下余项仍需直接核对实际图五染。

~~~text
16 20 25 47 122 141 142 167 219 228 253 259 345 382 444 568 626 1173 1366 2478
~~~

对已固定的 \(Q\)，先取其四个支持集的交 \(W\)。第五点 \(z\) 的支持如果与 \(W\) 无交，才是缺口候选。进一步要求五份删点见证，须使 \(z\) 的支持分别和四个 \((\bigcap_{i\in Q\setminus\{j\}}S_i)\setminus W\) 相交。将这两个规则直接应用到 122 份见证即可复算上面的余项。编号沿用起始几何清单的零起始顺序。 [候选公式与色证档案](verification/five-minimal-cover/artifacts.tar.xz)

## 复算

档案保存八份增加删点条件的选择公式、可信色证库的版本索引、八个实际图及其五染公式和配色，以及 32 份贪心扩张、启动脚本和原始日志。档案 SHA-256 为 `97cb295c5b4b7c18bff48809d725e515d7835db6cd7286ca75afea2396a05384`。本次回放只依赖 Python 标准库和三份固定种子坐标。 [固定输入](finite-seed-amalgams.md)

~~~sh
replay=$(mktemp -d)
tar -xJf verification/five-minimal-cover/artifacts.tar.xz -C "$replay"
python3 -B -u verify-five-minimal-cover.py /path/to/seed-input --source . \
  --work "$replay/result" --output "$replay/replay.json"
cmp "$replay/result/independent-replay.json" "$replay/replay.json"
~~~
