# 五个互不相邻的平面点总可加入七边形底图

**定理。** 令 \(H\) 为[1693 点七边形底图](finite-seed-amalgams.md)。任取至多五个平面点，彼此之间没有单位距离，把它们加入 \(H\) 并补齐全部单位边，所得图恰需五色。

**证明。** 四个或更少新增点由[全平面四点定理](planar-four-point-closure.md)覆盖。若第五点与旧点或另一新增点重合，点集去重也落入该情形。否则，任一新增点若至多有四个旧单位邻点，先删去它，把其余点加入并五染，再补一个未用色即可。这里用到了该点与其它新增点不相邻。底图包含 \(G_{449}\)，故始终有五色下界。

余下只需考察有至少五个旧邻点的位置。由[高接触位置归约](five-point-four-old-reduction.md)，这些位置均在 \(M_3\) 内。用 294 个单位步重建所有位置、旧邻点表及新增单位边。按旧邻点数降序排列的 5426 个四旧邻起的位置中，前 2744 个位置恰为所需全集，彼此有 6888 条单位边。底图的 984 份[已存五染](three-old-terminals-complete.md)逐份在 10,182 条旧边上复核。

## 最后一个位置的反向查表

记 \(\mathcal C\) 为上述 984 份底色。对候选位置 \(i\) 记
\[
 A_i=\{c\in\mathcal C:\text{位置 }i\text{ 的旧邻点在 }c\text{ 下未用遍五色}\}.
\]
对互不相邻的位置组 \(T\)，一份底色可扩张到 \(T\) 当且仅当属于 \(\bigcap_{i\in T}A_i\)，因为各位置可以独立选色。因此只需排除交集为空的独立五元组。

设已选位置的共同可用底色为 \(R\)，初始 \(R=\mathcal C\)。可选位置集 \(E\) 初始为全部 2744 个位置。对每个底色 \(c\) 构造列 \(B_c=\{i:c\notin A_i\}\)，按列长升序排列，等长则保留原次序。选 \(R\) 中最先的一列 \(B_c\)。补成空交集的任何方案至少需要一位在 \(B_c\cap E\) 中。按位置编号依次分枝选 \(i\)，递归到 \(R\cap A_i\)，从 \(E\) 中删去 \(i\)、其全部单位邻位及本次分枝已经经过的各兄弟位置。由方案在该列的最先选中位置，所有可能方案恰归入一个分枝。程序在深度零至三逐一检查 \(R\ne\varnothing\)，故每次都有列可选。

在深度三时，仍按同一规则选第四位 \(i\)。把排序后的前 128 份底色分为八个 16 元窗口。对每个窗口 \(W\) 及每个 \(U\subseteq W\)，预先列出
\[
                          L_W(U)=\{j: A_j\cap U=\varnothing\}.
\]
实现时对每个 \(j\) 枚举 \(W\setminus A_j\) 的全部子集，包括空集，向对应的表中写入 \(j\)。选择使 \(|W\cap R|\) 最大的窗口，在表中取 \(U=W\cap R\cap A_i\)。任何能补全空交集的第五位都属于 \(L_W(U)\)。逐个排除已删位置、第四位及与第四位相邻的位置，再在全部 984 份底色上检验 \(R\cap A_i\cap A_j=\varnothing\)。故窗口只用于缩短候选清单，全体可用底色均参与最后判定。

从深度零至四，实际访问的分枝数依次为
\[
                    1,\ 233,\ 48\,830,\ 8\,625\,128,\ 1\,436\,306\,404.
\]
查表共返回 48,681,016,988 个末位候选，经过位置和邻接排除后，34,292,003,918 次全底色检验均有可用见证。因而全部独立五元组可五染。∎

[几何与底色核验](verify-five-independent-cover.py) · [分枝核验](verify-five-independent-cover.cpp) · [复算计数](verification/five-independent-all/independent-result.json) · [Kanako 回执](verification/five-independent-all/kanako.log)

## 复算

使用 Python 标准库、C++17 和[三份固定种子坐标](finite-seed-amalgams.md#复算)。程序先生成可用底色位串和单位边，输入摘要由复算计数中的 instance_sha256 给出。无需 SAT 求解器。下列命令从本目录运行，工作目录选用临时空目录。

~~~sh
src=$PWD
work=$(mktemp -d)
cd "$work"
bash "$src/run-five-independent-cover.sh" "$src" /path/to/seed-input --expect-closed
cmp "$src/verification/five-independent-all/independent-result.json" independent-result.json
~~~
