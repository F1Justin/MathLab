# 含三旧接触点的五点路径和五圈不能阻断五染

给 1693 点底图 \(H\) 加入至多五个平面点。如果新增图的最大度至多二，且至少有一个新增点至多接触三个旧点，则扩张恰需五色。

任意四点扩张已有五染。潜在反例恰加五点，全部在 \(M_3\)，每个新增点至少有三个旧邻点且总度至少五。包含旧度三点时，新增图不连通的情形已有五染，全体旧度至多三的情形也已有五染。余下只需检查同时含三旧接触和四个以上旧接触的连通五点图。最大度至多二时，它只能是五点路径或无弦五圈。 [任意四点定理](planar-four-point-closure.md) · [至少三旧接触](five-point-three-old-reduction.md) · [断开三旧接触](five-point-disconnected-three-old-closure.md) · [全点至多三旧接触](three-old-list-flexibility.md)

五点路径的两端各至少有四个旧邻点。以路径中点为根，每一侧由一个单位距离的近点和一个离根更远的叶点组成。对指定根颜色，按位计算哪些底模能给整条两点臂补色。两条臂相容，恰当且仅当某个根颜色的两个支持位集有交。枚举时只在位集检测没有见证后，才检查两臂之间以前略去的单位边。总共核对 15,053,454 对两臂候选，其中每个真实五点路径都在枚举内，最终没有真实缺口。

五圈以最小坐标为根，选取两条两点臂，再以两臂叶端之间的单位边闭合。要求没有其他跨臂单位边，以叶端顺序去掉反向计数。对全部 34,221 个真实无弦五圈，沿实际单位边枚举可选色并与底模位集求交。每个五圈均有补色见证。两分支使用同一组 984 份逐边核验的旧五染。 [旧五染库](three-old-terminals-complete.md) · [复算源码](planar-exterior/verify-five-mixed-path-cycle.py) · [原始回执](verification/five-mixed-path-cycle/five-mixed-path-cycle-kanako.log) · [路径回执](verification/five-mixed-path-cycle/path.json) · [五圈回执](verification/five-mixed-path-cycle/cycle.json)

因此五点极小非五染扩张若有旧度三点，其新增图必须连通、最大度至少三，且有一个新增点至少有四个旧邻点。

~~~sh
python3 -B -u planar-exterior/verify-five-mixed-path-cycle.py /path/to/input \
  --source . --output /tmp/five-mixed-path-cycle.json --mode cycle --mode path \
  --seconds 166 --gap-limit 0 --expect-closed
~~~
