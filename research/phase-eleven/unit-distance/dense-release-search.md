# 4437 点真图的逐次解锁搜索

从 3942 点已核验五染出发，把其余 495 点加入真实 4437 点几何图，保留全部 33,226 条单位边。在这 495 点中逐点选取冲突最少的相位，开放直接同色的已染邻点，再把余下的 3497 个初始色号作为试探假设。每次带假设查询返回无解，就依据求解器的假设核解除部分固定色。所有固定色最终撤销后，使用同一静态全图公式继续求解。 [3942点真五染](dense-induced-3942.md) · [4437点准确几何](dense-seed-4437.md) · [搜索程序](solve-dense-by-releasing-colours.py)

该运行开放了 445 个初始已染点，共试探 400 次。在带固定色的阶段返回 395 个假设核。无固定色条件下又执行 56,011 次冲突，最终返回 `UNPINNED_UNKNOWN`。结果记录每次试探、每个假设核的大小、实际移除的固定色与最终空假设集。 [原始回执](verification/dense-release-4437/dense-release-kanako.log) · [逐步记录](verification/dense-release-4437/release-result.json) · [最终假设](verification/dense-release-4437/final-pins.json) · [初始相位](verification/dense-release-4437/phase-five.txt)

~~~sh
python3 -B -u solve-dense-by-releasing-colours.py /path/to/input --source . \
  --geometry verification/dense-seed-4437 --initial verification/dense-induced-3942 \
  --work /tmp/dense-release --seconds 92 --probe-seconds 8 --drat-trim /path/to/drat-trim
~~~
