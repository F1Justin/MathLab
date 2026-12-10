# 混合旧接触的五点双叶图总可五染

给 1693 点底图加入五个平面点。假设新增图连通、最大度恰为三，又有一个新增点至多有三个旧邻点。指定度三星心时，优先取三旧接触，再按精确坐标次序取最小点。若唯一不与星心相邻的新增点接触星心两叶，则整图恰需五色。

三旧度三星心的双叶分支已有证书。这里用 5426 个至少四旧邻点的位置作为可能星心，保留至少一个三旧接触新增点的构型，并排除存在优先星心的重复情况。若两叶为 \(a,b\)，星心为 \(h\)，则第五点只能是 \(a+b-h\)。核对第五点位置、全部单位边和每点总度至少五。 [三旧星心双叶分支](five-point-three-old-two-shared.md) · [五点分母层](five-point-three-old-reduction.md)

核对 544,714 个五边构型和 32,127 个六边构型，共 576,841 个，均由 984 份底图真五染中的至少一份完成新增配色。由此完成所有含三旧接触点的指定星心双叶构型。 [验证程序](planar-exterior/verify-five-mixed-stars.py) · [确切计数](verification/five-mixed-stars-high/at-least-four-two-shared.json) · [原始回执](verification/five-mixed-stars-high/at-least-four-two-shared-kanako.log)

~~~sh
python3 -B -u planar-exterior/verify-five-mixed-stars.py /path/to/input \
  --source . --output /tmp/high-two-shared.json --center at-least-four \
  --mode two-shared --seconds 60 --gap-limit 0 --expect-closed
~~~
