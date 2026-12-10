# 三旧度三星心的双叶闭合

在 1693 点底图上加入五个平面点。其新增图连通且最大度恰为三。若有一个度三新增点至多接触三个旧点，就在这种点中按精确坐标次序取一个指定星心 \(h\)。若唯一不接触 \(h\) 的新增点与 \(h\) 的两个新增邻点相邻，则整个扩张恰需五色。

既有定理把潜在反例限制在 \(M_3\) 的至少三旧接触位置，且排除了全体只有三个旧邻点的情况。设第五点 \(z\) 接触星心的两叶 \(a,b\)。\(h,z\) 是以 \(a,b\) 为圆心的两个单位圆交点，故 \(z=a+b-h\)。三不同交点不能同属两个单位圆，因而 \(z\) 与第三叶无边。只需遍历指定星心、两条共享叶和第三叶并检查这个唯一候选；完整单位步表核对各边以及每点总度至少五。 [五点至少三旧邻点](five-point-three-old-reduction.md) · [全体三旧邻点](three-old-list-flexibility.md)

按新增边数，核完 335,932 个五边构型与 55,503 个六边构型，共 391,435 个。对每个构型，沿实际新增单位边比较可用名单，并同 984 份真旧图五染的支持位集求交。所有构型都有共同的五染见证。 [验证程序](planar-exterior/verify-five-mixed-stars.py) · [完整计数](verification/five-mixed-stars-three/three-two-shared.json) · [原始回执](verification/five-mixed-stars-three/three-two-shared-kanako.log)

~~~sh
python3 -B -u planar-exterior/verify-five-mixed-stars.py /path/to/input \
  --source . --output /tmp/three-two-shared.json --center three \
  --mode two-shared --seconds 60 --gap-limit 0 --expect-closed
~~~
