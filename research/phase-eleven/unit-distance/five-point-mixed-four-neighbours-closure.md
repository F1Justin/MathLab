# 含三旧接触点的五点四邻星总可五染

给 1693 点底图加入五个平面点。若至少一新点至多有三个旧邻点，且新增图有一个点与另外四点全相邻，则扩张恰需五色。

潜在反例的新增点都在 \(M_3\)，每个至少有三个旧邻点、总度至少五。星心恰三旧接触的构型已闭合，因此只需从 5426 个至少四旧接触位置选择星心。四叶中至少有一个恰三旧接触点，它除星心外还须接触至少一片其它叶。由 294 个真实单位步枚举叶的位置、实际叶间边和各点总度。 [三旧星心的四邻分支](five-point-three-old-four-neighbours.md) · [五点分母层和接触归约](five-point-three-old-reduction.md)

符合条件的高旧度星心构型有 243,321 个，按新增边数五、六、七分别为 214,395、28,504、422。每个都在 984 份真底图五染中找到一份能够沿所有新增单位边补色的共同见证。合并先前三旧星心分支，含旧度三点的五点非五染障碍只能有新增最大度三。 [确切复算](planar-exterior/verify-five-mixed-stars.py) · [计数](verification/five-mixed-stars-high/at-least-four-four-neighbours.json) · [原始回执](verification/five-mixed-stars-high/at-least-four-four-neighbours-kanako.log)

~~~sh
python3 -B -u planar-exterior/verify-five-mixed-stars.py /path/to/input \
  --source . --output /tmp/high-four-neighbours.json --center at-least-four \
  --mode four-neighbours --seconds 66 --gap-limit 0 --expect-closed
~~~
