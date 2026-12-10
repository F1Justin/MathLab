# 三旧度三星心的单叶闭合

给 1693 点底图加入五个平面点。新增图连通，最大度恰为三。若有一个度三新增点至多接触三个旧点，则在这些点中按精确坐标次序选指定星心 \(h\)。若唯一不接触 \(h\) 的新增点恰接触它的一叶，整个扩张恰需五色。

从 \(M_3\) 的至少三旧接触位置选择星心、三叶和第五点 \(z\)。只与一叶 \(a\) 相邻的 \(z\) 至少需要四个旧邻点，从 \(a\) 的所有单位邻位中取满足旧度条件的位置，排除与其它三点重合或相邻的候选。重建星心和三叶之间的单位边并检查各点总度。指定星心选择同时检查全图最大度，含四邻点的形状转由四邻分支覆盖。 [三旧四邻分支](five-point-three-old-four-neighbours.md) · [三旧两叶分支](five-point-three-old-two-shared.md)

对四点组计算与 \(a\) 取各指定颜色相容的底模集合，再和第五点能避开该色的底模集合相交。共核对 3,798,814 个真实构型，其中新增边数四、五、六分别为 2,882,171、914,541、2102。984 份逐边验证的底模覆盖每个构型。 [验证程序](planar-exterior/verify-five-mixed-stars.py) · [精确计数](verification/five-mixed-stars-three/three-one-shared.json) · [原始回执](verification/five-mixed-stars-three/three-one-shared-kanako.log)

合并三旧星心的四邻、两叶、一叶分支，核完 4,428,393 个构型。五点极小非五染扩张若含一个三旧度点，则新增图连通且最大度至少三，任何达到最大新增度的点都至少有四个旧邻点。 [断开三旧接触](five-point-disconnected-three-old-closure.md) · [路径和五圈](five-point-mixed-degree-two-closure.md)

~~~sh
python3 -B -u planar-exterior/verify-five-mixed-stars.py /path/to/input \
  --source . --output /tmp/three-one-shared.json --center three \
  --mode one-shared --seconds 102 --gap-limit 0 --expect-closed
~~~
