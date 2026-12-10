# 两张反射拼接图的六色证书

令 \(H\) 为[固定的 1693 点底图](finite-seed-amalgams.md)。对 \(H\) 中两点 \(a,b\)，以通过两点的直线反射得到 \(\mathscr R_{a,b}H\)，并取 \(H\cup\mathscr R_{a,b}H\) 的全部单位边。对以下两组距离二端点，整个拼接已有显式六染，色数在五与六之间。

| 旧端点编号 | 点数 | 单位边 | 两副本共用点 | 新增跨副本边 |
| --- | ---: | ---: | ---: | ---: |
| 257、1646 | 3133 | 20405 | 253 | 826 |
| 250、1642 | 3135 | 20385 | 251 | 810 |

编号从零开始，按底图十二个缩放整数系数的字典序排列。这两例来自 1802 种非平凡且改变点集的保端点等距变换，以重合点数优先选出。六染由 CaDiCaL 给出，每条单位边再用实际坐标重建并逐条核对。普通五染以及指定两端同色的五染，在对应的有限次运行中均返回未判定。对 3133 点图改用另一版 CaDiCaL 并将普通五染时限增至 120 秒，仍未判定。下界五来自底图本身。[反射筛选回执](verification/reflection-amalgams-kanako.log) · [3133 点求解](verification/reflection-proof-001-kanako.log) · [3135 点求解](verification/reflection-proof-002-kanako.log) · [额外求解](verification/reflection-proof-001-cadical195-kanako.log)

每个坐标由十二个整数 \(v_0,\ldots,v_{11}\) 和一个共同的正整数比例 \(D\) 给出，表示 \(\sum_k v_k \xi^k/D\)，其中 \(\xi=e^{i\pi/21}\)。验证器按三份种子重新生成底图，用反射公式检查整个点集确为所称并集。然后用有限域必要条件筛选全体点对，并在整系数环内重建每条单位边。逐点色字每个字符表示一个点的标签 \(0,\ldots,5\)。[3133 点坐标](verification/reflected-001.json.gz) · [3133 点六染](verification/reflected-001.six.txt) · [3135 点坐标](verification/reflected-002.json.gz) · [3135 点六染](verification/reflected-002.six.txt) · [独立复算](verification/reflected-amalgam-colourings-final-kanako.log)

~~~sh
python3 -B verify-reflected-amalgam-colourings.py /path/to/seed-inputs
~~~
