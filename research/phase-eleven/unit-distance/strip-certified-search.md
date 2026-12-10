# 三层条带的双侧证书搜索

3462 点条带的中层必要公式现在可接两侧的真实名单染色。若一侧的名单染色无解，外层求解器提取禁色假设核，并把它作为单位子句另行生成 DRAT 证明。每个核在加入中层公式前都由独立检查器核验。两侧同时可染时，输出完整的五染并检查全部 22306 条几何单位边。[坐标与六染上界](line-strip.md) · [中层公式](strip-list-propagation.md) · [搜索与证书复跑](continue-strip-list-search.py)

给定中层颜色，从实际跨边禁色出发，在外层做单色名单传播至固定点。每个传播后的禁色都由当前中层状态和必要公式蕴含。对一侧 $K$ 的禁色核，证明输入是该侧一层的五染公式与 $K$ 对应的单位禁色。若这份输入不可满足，中层必须满足 $\bigvee_{(v,c)\in K}\neg B^{\text{侧}}(v,c)$。这个子句是原三层真五染的必要条件，也排除刚取得的中层模型。

中层求解器可在搜索中增添已证子句。若它报告不可满足，再以原必要公式和全部经核验的子句组成静态 CNF，生成并独立检查其 DRAT。复算逐份从坐标重建原始公式与单位禁色，避免依赖求解会话里的子句加入顺序。静态中层证明通过即排除该条带的五染，配合已有六染就得到恰需六色。

## 运行和复验

用 PySAT 1.9.dev27 提供的 CaDiCaL 1.9.5 或 3.0.0。证书以二进制 DRAT 流式保存。核验器固定到 DRAT-trim 2e3b2dc，源码 SHA-256 为 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`，可用 `cc -O2 -D_GNU_SOURCE drat-trim.c -o drat-trim` 编译。[PySAT 1.9.dev27](https://pypi.org/project/python-sat/1.9.dev27/) · [DRAT-trim 2e3b2dc](https://github.com/marijnheule/drat-trim/blob/2e3b2dc0ecf938addbd779d42877b6ed69d9a985/drat-trim.c)

~~~sh
python3.13 continue-strip-list-search.py search /path/to/inputs /path/to/run \
    --drat-trim /path/to/drat-trim --seconds 120
python3.13 continue-strip-list-search.py verify /path/to/inputs /path/to/run \
    --drat-trim /path/to/drat-trim
~~~

`prove` 直接在静态中层公式上出证书，可从空工作目录开始，也可接上已有的禁色核。它找到的中层模型会供下一次 `search` 作为软相位。在同一工作目录续跑时，程序重核既有禁色核及相应的 `outer-*.drat`。`verify` 无需 PySAT。`five-colours.txt` 保存逐点五染，`middle.drat` 保存静态中层不可满足证书。求解用时间软限，外层单份证明的核验时限可另设，整次长跑由串行守卫控制。

本机轻量检查用实际条带中含三角矛盾的已证核分别生成了两份二进制证明，CaDiCaL 1.9.5 生成 271 字节、CaDiCaL 3.0.0 生成 915 字节，DRAT-trim 均通过，损坏的证明被拒绝。空台账下重建的静态中层 CNF 与已冻结 SHA-256 一致。轻量搜索没有给出三层条带的普通五染判定。

## Kanako 搜索回执

取 3402 点部分五染的 1124 个中层标签，补出其余 30 位以形成软相位。这份相位在中层有 22 条同色边，求解时没有把任何相位写成硬子句。CaDiCaL 3.0.0 在串行守卫内搜索了 483.026 秒，累计 3,360,102 次冲突。首个中层候选仍未找到，复验状态为未知。没有生成外层割核或静态不可满足证书。[部分五染](strip-partial-five.md) · [软相位](verification/closed-list-middle-from-partial.txt) · [原始回执](verification/closed-list-cadical300-480-kanako.log)

## 按空点邻域释放旧颜色

在 3402 点真五染基础上，将条带中无色点到顶点的图距离作为释放顺序。直接对 3462 点及其 22306 条单位边编码。半径一、二、三分别固定 2443、419、14 个旧点，半径四全释放。三角形及剩余两色的首次出现只用于全局颜色对称化。

240 秒的搜索在半径一返回条件不可满足，在全释放阶段以累计 2400141 次冲突结束，状态为 `UNKNOWN`。半径一的判断仅为求解器回执，未导出不可满足证书。完整条带的五染仍待判定。[驱动](search-strip-fixed-neighbourhoods.py) · [Kanako 回执](verification/strip-neighbourhood-repair-kanako.log)

在仓库根目录准备 `verify-seed-amalgams.py` 指定的精确坐标输入以及带 CaDiCaL 3.0.0 的 PySAT，再运行

```sh
PYTHONPATH=research/phase-eleven/unit-distance python3 -B research/phase-eleven/unit-distance/search-strip-fixed-neighbourhoods.py research/phase-eleven/unit-distance INPUT_COORDINATES OUTPUT_COLOURS
```
