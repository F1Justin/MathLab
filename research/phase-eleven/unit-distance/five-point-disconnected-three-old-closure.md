# 含至多三旧邻点的断开五点扩张总可五染

设 \(H\) 为 1693 点七边形底图。加至多五个平面点，若新增图不连通，且至少一个新增点至多有三个 \(H\) 单位邻点，所得扩张恰需五色。潜在的断开五点非五染扩张因而只用 \(M_3\) 内至少四旧接触的 5426 个位置。

任意四点扩张已有五染。若存在反例，新增点恰有五个，且每个总度至少五。既有两旧接触定理使全部新增点属于 \(M_3\) 并各至少有三个旧邻点。选一个恰有三个旧邻点的新增点，它至少有两个新增邻点，因此所属组件有三个或四个点。余下组件只能是两个孤点、一条边或一个孤点。若该组件恰有三个点，则它是路径或三角形。路径含有恰三旧接触点，且只有中点可能恰三接触。 [四点定理](planar-four-point-closure.md) · [两旧接触闭合](five-point-three-old-reduction.md)

在 11,832 个至少三接触的精确位置内枚举三点和四点的连通组件，保留总度达到五且含恰三旧接触点的构型。每个构型的支持位集由所有能按真实单位边补色的底图五染组成。三点路径与三角形分别用路径名单和 Hall 条件求支持，四点星及其有叶边变体按中心颜色求支持，四点路径和四圈用逐顶点列表递推求支持。 [三点位集公式](verify-four-disconnected-edges.py) · [四点形状的精确枚举](connected-four-plane-attachments.md)

对另一个组件，同样记录它在哪些底模下可以补色。一条孤立边的两端至少有四个旧邻点，从 18,432 条局部候选边中取。每个孤点至少有五个旧邻点，从 2744 个局部候选位置中取。用反向位列找出完全阻断主组件支持的边、孤点或孤点对，再逐条确认是否真的与主组件无单位边且互不重叠。两个孤点还须彼此无单位边。若没有这种真实阻断，则所有组件能由同一个旧五染同时补色。

两个三点主组件分支各核对 57,092 个路径和 6143 个三角形，四点主组件分支核对 1,245,144 个构型。三支均无缺口。 [复算源码](planar-exterior/verify-five-three-old-disconnected.py) · [原始回执](verification/five-three-old-disconnected/three-old-disconnected-kanako.log) · [三点加边](verification/five-three-old-disconnected/three-and-edge.json) · [三点加两个孤点](verification/five-three-old-disconnected/three-and-two-isolates.json) · [四点加孤点](verification/five-three-old-disconnected/four-and-isolate.json)

~~~sh
python3 -B -u planar-exterior/verify-five-three-old-disconnected.py /path/to/input \
  --source . --output /tmp/five-three-old-disconnected.json \
  --seconds 270 --gap-limit 0 --expect-closed
~~~
