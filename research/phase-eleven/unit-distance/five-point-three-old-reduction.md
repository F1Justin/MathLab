# 五点非五染扩张的每个新增点至少有三个旧邻点

在 1693 点七边形底图 \(H\) 上加至多五个任意平面点。只要一个新增点至多有两个 \(H\) 单位邻点，所得图就恰需五色。若五点非五染扩张存在，所有新增点都来自 \(M_3\) 内的 11,832 个至少三旧接触位置。

若有反例，任意四点扩张定理说明新增点恰有五个且各自总度至少五。五点分母层定理把新增点限制在 \(M_3\)，并保证所有新增点至少有两个旧邻点。在新增图不连通时，任一个恰有两个旧邻点的新增点只能在含四点的组件中，余下是一个孤点，已有完整五染证书。故只需处理新增图连通且至少一个点 \(h\) 恰有两个旧邻点的情形。 [任意四点定理](planar-four-point-closure.md) · [五点分母层归约](planar-five-point-reduction.md) · [断开情形](five-point-disconnected-two-old-closure.md)

\(h\) 至少接触三个新增点。若有四个新增邻点，就从 \(h\) 的单位邻位直接选四个不同位置，并核对全部叶间边。若有三个新增邻点，记它们为 \(a,b,c\)，第五点为 \(z\)。圆上三点唯一确定圆心，所以 \(z\ne h\) 至多接触两叶，连通性又要求至少接触一叶。接触两叶 \(a,b\) 时，\(z=a+b-h\) 是以 \(a,b\) 为圆心的另一个交点，仅需检查这一点及其第三叶。接触一叶 \(a\) 时，从 \(a\) 的全部单位邻位中选旧度至少四的点，删掉 \(h\) 和它的邻位、\(b,c\) 的邻位。每一分支都按实际单位边复核总度至少五的条件。枚举中的预筛用整张叶圆的邻点数作为叶间度数上界，真正计入总度的只是在该构型中选出的叶边。

以 294 个 \(M_3\) 单位步重建 31,677 个至少两旧接触位置间的 203,460 条单位边。其中 19,845 个位置恰有两个旧邻点，可作为 \(h\)。颜色计算从 984 份逐边核验的旧五染出发，按每点旧邻点颜色删除名单项。四邻分支和接触两叶分支直接在位集上枚举允许的不同颜色。接触一叶时，先算四点组在 \(a\) 取各指定色时可补色的底模集合，再与第五点能避开该色的底模集合相交。同一个交中的模型给出整个新图的五染。 [底图五染库](three-old-terminals-complete.md)

四邻分支核完 140,839 个带星心的构型，三邻且第五点接触两叶核完 315,002 个，只接一叶核完 3,285,918 个。三个分支均没有见证缺口。结合断开分支，任一达到最小度数的五点非五染扩张必须使五个新增点都至少接触三个旧点。 [验证程序](planar-exterior/verify-five-two-old-connected.py) · [原始回执](verification/five-two-old-connected/five-two-old-connected-kanako.log) · [四邻计数](verification/five-two-old-connected/four-neighbours.json) · [两叶计数](verification/five-two-old-connected/two-shared.json) · [一叶计数](verification/five-two-old-connected/one-shared.json)

~~~sh
python3 -B -u planar-exterior/verify-five-two-old-connected.py /path/to/input \
  --source . --output /tmp/five-two-old-connected.json --gap-limit 0 --expect-closed
~~~
