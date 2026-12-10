# 五点非五染扩张的每个新增点至少有四个旧邻点

**定理。** 在 1693 点七边形底图 \(H\) 上加至多五个任意平面点。只要至少一个新增点至多有三个 \(H\) 单位邻点，扩张就恰需五色。因此五点非五染扩张若存在，只能由 \(M_3\) 中至少有四个旧邻点的 5426 个位置组成。

已知任意四点扩张可五染。取一个关于新增点包含关系极小的五点反例，则新增点总度各至少五，且每点至少有三个旧邻点。由假设恰有一处或多处三旧接触。全体三旧接触、断开新增图、新增最大度至多二以及新增最大度四均已有五染，因此只剩连通且最大度恰为三的混合接触新增图。 [四点定理](planar-four-point-closure.md) · [三旧度下界](five-point-three-old-reduction.md) · [全体三旧接触](three-old-list-flexibility.md) · [断开三旧接触](five-point-disconnected-three-old-closure.md) · [路径与五圈](five-point-mixed-degree-two-closure.md) · [四邻星](five-point-mixed-four-neighbours-closure.md)

指定一个度三星心 \(h\)，优先取三旧接触，同类取最小坐标。第五点 \(z\) 恰是唯一与 \(h\) 无边的新点。连通性保证它至少接触一叶，两个不同圆心的单位圆至多有两个交点，所以它至多接触两叶。双叶分支及三旧星心的单叶分支均已闭合。 [双叶闭合](five-point-mixed-two-shared-closure.md) · [三旧星心单叶](five-point-three-old-one-shared.md)

最后只剩至少四旧接触的指定星心，且第五点仅接触其中一叶 \(a\)。\(z\) 有至少四个旧邻点。由 \(a\) 的所有真实单位邻位生成 \(z\)，排除任何重合及其到星心和另外两叶的单位边。准确重建叶间边，核对总度、混合旧接触及指定星心条件。枚举 \(a\) 的颜色，对星心和三叶找共同的底模，再与第五点能避开这一个颜色的底模位集求交。

该分支核对 3,701,882 个构型，按新增边数四、五、六分别为 2,814,426、885,901、1555。984 份逐边核验的底图五染覆盖全部构型。至此所有含三旧接触点的五点反例形状均被排除。 [无求解器复算](planar-exterior/verify-five-mixed-stars.py) · [完整计数](verification/five-mixed-stars-high/at-least-four-one-shared.json) · [原始回执](verification/five-mixed-stars-high/at-least-four-one-shared-kanako.log)

~~~sh
python3 -B -u planar-exterior/verify-five-mixed-stars.py /path/to/input \
  --source . --output /tmp/high-one-shared.json --center at-least-four \
  --mode one-shared --seconds 92 --gap-limit 0 --expect-closed
~~~
