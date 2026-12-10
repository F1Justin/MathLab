# 66 个诱导图的全点对五染覆盖

**定理。** 固定 1693 点单位距离图 \(H\)，设 \(P\) 是 \(M_3\) 中至少有四个旧单位邻点的 5426 个位置。存在 66 个 \(H\cup P\) 的五染诱导子图，覆盖 \(P\) 中全部 14,718,025 对互异位置。每一对的两个位置在同一份色证中出现，包含两点间可能存在的单位边。每个诱导子图有 6081 至 6199 点。 [底图坐标](finite-seed-amalgams.md) · [独立复算](verification/five-shortest-cover/independent-replay.json)

起始 64 份色证覆盖除 \((14,250)\)、\((96,402)\) 之外的所有点对。实际重建这两对分别和 \(H\) 所成的 1695 点诱导图，得到 10,200、10,198 条单位边。两图各找到一份普通五染，分别沿实际单位边扩张到 6173、6149 点。加入后将 5426 个位置的支持集按包含关系缩至 1974 个极小代表。独立复算逐边核对色证，核对原位置到代表的支持包含关系，并穷尽代表点对，验证没有不交支持。原位置的支持包含对应代表的支持，因此各原点对都有共同见证。见证只需用 66 份，随后获得的色证不参与这一步证明。 [原始两对缺口](five-induced-cover-pair-frontier.md) · [运行原始日志](verification/five-shortest-cover/kanako.log)

## 三点及以上的限时试算

对每个上限 \(k=2,3,4,5\)，选择问题寻找至多 \(k\) 个极小代表，使其支持交为空。每份已知五染对应一个补集子句，恰当阻止所有位置均落在该色证的诱导图中。对上界使用前缀阈值等价式，约束最终阈值 \(k+1\) 为假。覆盖判据容许代表重合后删去重复位置。每轮实际保存原位置及代表映射、所有前缀色证编号和可重建的选择 DIMACS。若找到点组，直接按真实坐标重建单位图，并检验普通五染。 [搜索源码](search-five-shortest-cover.py) · [独立验证器](verify-five-shortest-cover.py)

27 次选择给出 26 个实际图及一次两点闭合。各图都有已逐边复核的普通五染，覆盖库因而增至 90 份。上限为三、四、五的三档均到达八次试验的上限，每次实际选出三个位置。此轮没有进入四点或五点实际图判定，三点覆盖也未穷尽。完整 7119 点几何图的五染判定仍开放。 [搜索回执](verification/five-shortest-cover/shortest-cover-result.json)

## 复算

档案包含从 64 到 90 份诱导五染的增补记录、27 份选择公式和映射、26 份真实图、五染 CNF 和色证，以及实际启动脚本与原始日志。档案 SHA-256 为 `f1834a10834ba38fce716d365b2afec681d7918a41df305442ed8c5d422817a9`。本次证明复算仅需 Python 标准库及三个固定种子坐标文件。 [完整档案](verification/five-shortest-cover/artifacts.tar.xz) · [固定输入](finite-seed-amalgams.md)

~~~sh
replay=$(mktemp -d)
tar -xJf verification/five-shortest-cover/artifacts.tar.xz -C "$replay"
python3 -B -u verify-five-shortest-cover.py /path/to/seed-input --source . \
  --work "$replay/result" --output "$replay/replay.json"
cmp "$replay/result/independent-replay.json" "$replay/replay.json"
~~~
