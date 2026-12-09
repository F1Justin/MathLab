# 50 速度核心的精确扩展结果

2026 年 12 月 9 日原始证明、冻结记录与先行工作复核。孤独度的定义为
\[
 \gamma(v,s)=\max_{t\in\mathbb R/\mathbb Z}\min_i\|v_it+s_i\|,
\]
其中 \(v_i\) 是互异正整数，\(\|x\|\) 是到最近整数的距离。

## 陈述和范围

令 \(D=\{31,37,41,43,47,49,53,55\}\)，\(S=\{1,\ldots,58\}\setminus D\)。58 名跑者包含速度集合 \(S\)，并且存在同一时刻 \(\tau\) 使 \(\|s_j+j\tau\|\le4/9735\) 对所有 \(j\in S\) 成立。另外八人的速度为任意与核心互异的正整数，起始相位任意。此类上 \(\gamma\) 的最小值为 \(1/59\)，由速度 1 至 58、零相位达到。结论量化了每个允许的 50 人相位和所有无界八人扩展。一般 58 人问题仍开放，超出这一近同步相位范围或改动指定核心均需另证。

第一个证明还有一个更一般的有限扩展定理。给定非空固定速度前缀，允许相位自由或在有理紧多面体可行集内，阈值 \(d\in(0,1/2)\) 为有理数，余下 \(h\) 个速度无界且 \(2dh<1\)。存在 \(\gamma<d\) 的合法补全是可决定的。若当前前缀能弱覆盖，精确线性消元可选择有理相位，只需加一个速度使有限个边界时间落在整数上，剩余席位填任意互异速度。若不能弱覆盖，设最优前缀半径为 \(d+\delta\) 且最大前缀速度为 \(V\)。连续性和速度的 Lipschitz 界给出长度 \(2\delta/V\) 的未覆盖区间；每个速度 \(v\) 在长度 \(L\) 的区间内严格覆盖的测度至多 \(2dL+2d(1-2d)/v\)。因而
\[
 v_{\min}\ \le\ \frac{d(1-2d)hV}{(1-2dh)\delta}.
\]
枚举下一速度并递归，在 \(h=0\) 时做严格覆盖判定。这给出有效有限树，没有预设八人的上限或全局 58 人的速度截断。

## 证明源和核验

| 时间（台北） | 原始来源 | 内容 |
| --- | --- | --- |
| 2026-11-30 18:08:00 | package1/api_runs/phase5_runners_0001/answer.md，1–24、26–149、151–165 行；同目录原始 API response.json 完成时间 1796033280 | 第一份完整证明。以有理格点的平移区间迫使六个素数倍，再以 49、55 的复合模剩余容量迫使两人。最后用 59 网格、成对的符号剩余类和两个平移时刻。151–165 行给有限扩展判定。 |
| 2026-11-30 18:11:52 | research/phase-five/verification/runner-core-arithmetic.json；公开冻结副本 research/phase-six/notes/evidence/runner-core-arithmetic.json | 精确有理检查。第一证明用到的最大素因子余因上界为 \(7315/389\)，两复合上界 \(10089/727\)、\(177/8\)，无速度逼近或采样。 |
| 2026-11-30 18:46:21 | package1/api_runs/phase5_runners_618fce2e0fc818/answer.md，7–130、132–152 行；原始 API response.json 完成时间 1796035581 | 另一模型上下文重证。通过不同的短区间和 55 的四乘十数组计数迫使八个唯一角色，在核心速度 29 对齐后构造九个核心合格测试点，每个自由跑者至多排除其一。 |
| 2026-11-30 23:28:14 | 主仓库 5aac568bf0b199fe1bb2efc4ab0efd70de85091f，research/phase-six/notes/shifted-lonely-runner.md | 可定位的首个 Git 冻结，供公开引用。公共精确复演文件为同目录 verify_examples.py。旧固定 57 人 Lean 证明不覆盖这项新定理。 |

重构复核了第一证明的周期测度误差，素数网格只需剩余候选容量，复合模数的同余重数不可套用素数计数。若只测各有理网格中心，一个高公共倍数可同时处理全部中心；区间论证排除这种情况。最后两时刻使速度 1 与 58 的距离相等，其中一侧至少为 \(1/59\)。可归档的理论贡献包括约束类精确最小值和有限决策两个结论。书面证明和有限精确不等式复核已有，外部专家审查或 Lean 形式化未见记录。

[固定研究笔记](https://github.com/F1Justin/MathLab/blob/5aac568bf0b199fe1bb2efc4ab0efd70de85091f/research/phase-six/notes/shifted-lonely-runner.md) · [精确核验脚本](https://github.com/F1Justin/MathLab/blob/8dc9ab6bf92a07a874858adc82044f387273d0fa/research/phase-six/notes/verify_examples.py)

## 先行、同期与发行

Blanco、Criado 和 Santos 给出 5–17 人反例，Callens 在 10 月 31 日公开 18–38 人证书，后于 11 月 8 日公开 63 人证书。Solved Conjectures 后来给出 39–57 人的首见证书并形式化其 18–57 人全集。Poliakova 的构造覆盖 \(n\ge95\)。MV2 的主仓库状态于 12 月 8 日仍将 58–62、64–78、81、84–94 列为开放，并列出 79、80、82、83 的精确和 Lean 证书。本轮 12 月 9 日检索未找到一般 58 人的新反例或排除定理。

[Blanco–Criado–Santos v4](https://arxiv.org/abs/2603.24784v4) · [Callens 18–38](https://doi.org/10.5281/zenodo.23842167) · [Callens 63](https://doi.org/10.5281/zenodo.24051700) · [Solved Conjectures 归属核查](https://itsdavis.com/solved-conjectures/results/shifted-lonely-runner-counterexamples/) · [Poliakova](https://arxiv.org/abs/2609.23952) · [MV2 12 月 8 日状态](https://github.com/munimtechnologies/shifted-lonely-runner#status-2026-12-08-1030-utc)

MathLab 的 [固定 57 人扩展](https://hexagonmath.org/2611.01189v1) 固定的是 tomdif 的具体速度和相位，只有一名任意人及一些单独处理的破坏范围。这里固定另一组速度核心、允许其相位区间连续变化，且同时任意增加八人。MathLab 的 [兼容替换稿](https://hexagonmath.org/2611.01188v1) 有关于仿射局部规则的另一有限判别，输入和目标不同。Malikiosis–Santos–Schymura 的全配置有限检查论证对移位情形有附加条件；Beck–Everett 提供短整关系而非对给定核心的递归补全界。Zhang 的一项与少量速度替换相关工作研究同步情形，附录 §8.5 提出移位全局问题。该轮未找到这组 50 人核心或相同精确定理的外部在先陈述。现有公开载体是研究笔记；推荐将两条定理及其中一份自足证明集中写为短篇预印本，保持完全自由 58 人问题的现有表述。

[Malikiosis–Santos–Schymura](https://arxiv.org/abs/2411.06903v2) · [Beck–Everett](https://arxiv.org/abs/2609.06259v3) · [Zhang v3](https://arxiv.org/html/2608.13599v3#S8)
