# WT 正概率平滑与连续跑者目录

**WT 逼近。** 把已认证的支撑比例从 \(1.96355\) 降至 \(1.9545\)，构造指数提高到 \(\rho/1.9545\approx1.0687353\)。原来的 \(L^1\) 误差、外部一阶矩和完整表格代价仍保有相应的代数前因子。肩部叠加两个非负离散概率核，各自消去首条分支切线上的一个频谱值。分支切线误差随 lag 逐点估计，允许通过端点比较证明整条自相关非负。精确有理参数已通过 160 位 Arb 区间复算。[证明与条件](wt/positive-smoothing-and-lag-bounds.md) · [复算回执](verification/wt-repair.log)

**移位孤独跑者。** 任取速度与连续相位，覆盖链可随模型改变。65 人目录包含 75 个备选速度和 124 个相位区间，Z3 与 cvc5 均排除了严格覆盖。58 和 94 人目录达到本轮时限，既有 95 人严格覆盖通过正对照和独立区间合并。[连续模型和证书范围](runner/free-roster-continuous-boxes.md) · [双求解器回执](verification/replay.log)

WT 无条件最优指数、Schubert 一般行间交错和移位孤独跑者新规模仍待解决。

[逐项结果](verification/results.jsonl) · [源陈述](verification/source-statements.jsonl) · [文件摘要](verification/SHA256SUMS)
