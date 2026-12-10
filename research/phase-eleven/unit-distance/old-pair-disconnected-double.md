# 任意两个新增模点后，所有不同端点仍可异色

设 \(H\) 为已知恰需五色的 1693 点拼接。在它的任意至多两点局部化模扩张中，任取两个不同顶点，都存在一份普通五染使二者异色。原有结论覆盖指定点对含新增点，或两个新增点相距一的情形。余下的是两个旧端点 \(u,v\in H\)，两新增点 \(x,y\) 不相邻。 [至少一个新增端点](new-endpoint-inequality.md) · [新增边](adjacent-attachment-inequality.md)

若某个新增点的度至多四，删去该点，先用单点扩张定理实现异色，再补色。余下的 \(x,y\) 各有至少五个旧单位邻点，所以均在 \(M_3\)。用该层的 294 个单位步得到 2744 个合格坐标。 [单点扩张](one-extension-all-distinct.md) · [分母层归约](one-point-extension.md)

给定经逐边核验的一组底图五染 \(B\)，记 \(I_x\) 为在 \(x\) 的旧邻点已用尽五色的底模位集，\(D_{uv}\) 为把该旧点对染成异色的底模位集。由于 \(x,y\) 不邻接，每份底模可以分别给它们补色。因此 \((x,y,u,v)\) 缺少异色见证，恰当且仅当 \(D_{uv}\subseteq I_x\cup I_y\)。

程序先算出所有形式并集 \(I_x\cup I_y\) 的最大基数。对每个 20 位窗口，也可将这些并集的投影视为可覆盖，再取子集下闭包。两项剪枝都允许同一坐标出现两次和两坐标邻接，以给实际覆盖条件取上界。若 \(D_{uv}\) 的基数超过上界，或它在任一窗口中的投影落在下闭包之外，这对端点的全部两点扩张即已覆盖。本次回放中，七个投影上界没有进一步剔除基数筛选后的点对。

对经过剪枝的 \(D_{uv}\)，把底模按阻断它的合格孤点数量排序，选出 \(D_{uv}\) 的首位。若存在覆盖，至少一个新增点 \(x\) 阻断这份底模，只需枚举相应反向点表。再取 \(D_{uv}\setminus I_x\) 的首位缩小 \(y\) 的点表，检验 \(I_y\) 是否覆盖剩余的全部位。剩余位为空时遍历全表。最后剔除重合或相邻坐标。若两点均阻断首位，只计坐标次序递增的一组。Python 从固定种子重建几何，核对全部底模的 10182 条底图单位边，再按精确单位步导出候选的旧邻点及新增邻接。C++ 从这些邻点重新计算每个阻断掩码，输出的缺口坐标由 Python 再以原模型独立核对。

874 份底模共有 1,432,278 个旧端点对条件。形式并集的最大基数为 800。基数筛选后，对 1,251,944 个旧端点对执行完整反向位集检查，未出现任何缺口。主体在 Kanako 用时 49.93 秒。底模由原 802 份及随后两轮保留的 23 份、49 份投影组成。 [底模来源和补充档](shared-terminal-witnesses.md) · [独立运行回执](verification/disconnected-double-cpp-kanako.log)

~~~sh
python3 -B double-lock-cpp-bridge.py /path/to/input --source . \
    --more disconnected-extra-colourings.json.gz \
    --more disconnected-one-edge-colourings.json.gz \
    --geometry double-geometry.txt
c++ -std=c++17 -O3 double-lock-cover.cpp -o double-lock-cover
./double-lock-cover double-geometry.txt double-cover-receipt.txt 1000
python3 -B double-lock-cpp-bridge.py /path/to/input --source . \
    --more disconnected-extra-colourings.json.gz \
    --more disconnected-one-edge-colourings.json.gz \
    --cpp-report double-cover-receipt.txt --output disconnected-double-lock.json
~~~

结果中的 "no_bank_witness" 应为零。 [整数检查核心](double-lock-cover.cpp) · [几何接口](double-lock-cpp-bridge.py)
