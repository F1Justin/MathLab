# 接触四个新增点的三旧星心总可五染

给固定 1693 点底图加五个任意平面点。若有一个新增点至多有三个旧邻点，且与其余四个新增点全相邻，则扩张恰需五色。

潜在反例的新增点只能来自 \(M_3\) 中的 11,832 个至少三旧接触位置，且每点总度至少五。若五点都恰有三个旧邻点，整图已有五染。余下只取 6406 个恰三旧邻点的位置为星心，从它的单位邻位中选取四个不同位置，且至少一叶有四个或更多旧邻点。预筛用叶在星心单位圆上的全部单位邻位数作叶间度数上界，最终按实际所选四叶重新核对全部叶间边。 [五点分母层与三接触归约](five-point-three-old-reduction.md) · [全点至多三旧接触](three-old-list-flexibility.md)

共有 238,144 个符合度数的构型。按新增单位边数为四、五、六、七边，分别为 115,421、112,446、10,275、2。逐边核验底图的 984 份真五染，以每点旧邻点确定可用名单，再在实际新增单位边上比较允许的不同颜色。每个构型都有一份共同的底模和新增五染。 [复算代码](planar-exterior/verify-five-mixed-stars.py) · [计数](verification/five-mixed-stars-three/three-four-neighbours.json) · [原始回执](verification/five-mixed-stars-three/three-four-neighbours-kanako.log)

~~~sh
python3 -B -u planar-exterior/verify-five-mixed-stars.py /path/to/input \
  --source . --output /tmp/three-four-neighbours.json --center three \
  --mode four-neighbours --seconds 65 --gap-limit 0 --expect-closed
~~~
