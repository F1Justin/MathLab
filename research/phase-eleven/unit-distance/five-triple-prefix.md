# 三个固定三点组均可再加任意两点

沿用[七边形底图 \(H\)](finite-seed-amalgams.md)与[显式的高接触位置 \(p_i\)](five-fixed-prefix.md)。任取
\[
                    t\in\{1,3,40\},\qquad z,w\in\mathbb C .
\]
则 \(H\cup\{p_0,p_2,p_t,z,w\}\) 的诱导单位距离图恰需五色。

**证明。** 有重合时用[任意四点定理](planar-four-point-closure.md)。若 \(z,w\) 任一至多有三个 \(H\) 单位邻点，用[低接触五点定理](five-point-four-old-reduction.md)。否则两点来自已核准的 5426 个高接触位置，删去三个固定位置后有 \(\binom{5423}{2}=14\,701\,753\) 对。下界由 \(H\) 中的 \(G_{449}\) 给出。

将[984 份底图五染](three-old-terminals-complete.md)与[一份额外底图色证](triple-prefix-extra.json.gz)逐边核对。对每份底色，按表中编号次序枚举固定三点的颜色，用字典序第一份与旧点及三点间单位边相容的指派。没有指派时舍弃这份底色。三点合计只需 \(5^3\) 种尝试，各底色可以并行用位集表示。

在留下的扩张色证中，对每个候选位置 \(x\) 取避开所有已染单位邻点颜色的名单，邻点包括固定三点。记非空名单对应的色证集合为 \(A_x\)，名单恰为 \(\{c\}\) 的集合为 \(B_{x,c}\)。若 \(x,y\) 不相邻，则可用色证恰为 \(A_x\cap A_y\)。若相邻，则可用色证恰为
\[
           (A_x\cap A_y)\setminus\bigcup_{c=0}^4
                          (B_{x,c}\cap B_{y,c}).
\]
这是因为两个非空名单无法各取一个不同的颜色，当且仅当两者都是同一单元素集。

| 固定位置 | 留下的底色数 | 相邻对数 | 不相邻对数 | 相邻最少见证及取等位置 | 不相邻最少见证及取等位置 |
| --- | ---: | ---: | ---: | --- | --- |
| \(0,1,2\) | 46 | 18,382 | 14,683,371 | \(4\ (39,127)\) | \(1\ (5,127)\) |
| \(0,2,3\) | 48 | 18,381 | 14,683,372 | \(5\ (22,77)\) | \(3\ (1,83)\) |
| \(0,2,40\) | 86 | 18,380 | 14,683,373 | \(12\ (17,70)\) | \(6\ (1,127)\) |

各项最小值都是在这套确定的色证与指派规则下逐对计算所得。它们严格为正，故所有点对都能补色。∎

仅使用原 984 份五染时，固定 \(0,1,2\) 后恰有一对 \((19,127)\) 缺见证。额外底色取[固定四点档案](verification/five-fixed-prefix/artifacts.tar.xz)中从零计数的第 91 份诱导五染在 \(H\) 上的限制。该份诱导五染已含这五个位置。增加这份底色后，按同一字典序指派重新计算所得的缺口为零。 [初次逐对结果](verification/five-triple-prefix/initial.json) · [初次回执](verification/five-triple-prefix/initial-kanako.log) · [最终逐对结果](verification/five-triple-prefix/final.json) · [最终回执](verification/five-triple-prefix/kanako.log)

[验证程序](verify-five-triple-prefix.py)只依赖 Python 标准库。固定输入与既有几何验证器相同。去掉额外底色和闭合断言，可复现初次计数。

~~~sh
python3 -B -u verify-five-triple-prefix.py /path/to/seed-input --source . \
  --prefix 0,1,2 --prefix 0,2,3 --prefix 0,2,40 --more triple-prefix-extra.json.gz \
  --output /tmp/triple-prefix.json --expect-closed
cmp verification/five-triple-prefix/final.json /tmp/triple-prefix.json
~~~
