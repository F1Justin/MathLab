# 五个独立附件的增量覆盖搜索

固定 1693 点底图 \(H\)。若五个彼此无单位边的新增点使图不能五染，每个点都至少有五个旧单位邻点，否则先给四点扩张五染，再给该点补色。已认证的候选有 2744 个，均在 \(M_3\)。对一份已核验的底图五染，新点会阻断扩张，恰当且仅当其旧邻点用遍五色。所求位置组须同时击中每份底模的阻断列，并且不含单位边。 [四点定理](planar-four-point-closure.md) · [独立四点的位集证书](independent-four-attachments.md)

984 份底模对应 977 个不同的阻断列。若一列包含另一列，击中较小列已足以击中较大列。删去包含列后剩 935 列。增量求解初始加入 24 列，每份放宽公式的解都与完整阻断列逐一比较，最多补入六个反例列。Kanako 上 CaDiCaL 3.0.0 找到 14 份放宽公式的解，共激活 108 列。下一次选择查询返回 `SELECTOR_UNKNOWN`。这次没有得到覆盖完整底模的独立五点组，实际单位图五染阶段没有启动。 [搜索源码](grow-five-independent-lazy.py) · [原始回执](verification/independent-five-lazy-kanako.log) · [最终选择状态](verification/independent-five-lazy-result.json) · [已激活的 108 列](verification/independent-five-lazy-clauses.json.gz)

复算使用 Python SAT 中的 CaDiCaL 3.0.0。仅在选择公式给出无解或实际候选给出无解时，入口才读取独立 DRAT 验证器。

~~~sh
python3 -B -u grow-five-independent-lazy.py /path/to/input --source . \
  --work /tmp/independent-five-lazy --seconds 110 --select-seconds 22 \
  --candidate-seconds 18 --prove-bound --drat-trim /path/to/drat-trim
~~~
