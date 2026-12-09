# Goldbach 固定 105 次弧的三条提交

2026-12-09 台北。局部任务使用相同的固定主弧定义。写 \(e(t)=e^{2\pi it}\)，
\[
 S_n(t)=\sum_{k=1}^n\Lambda(k)e(kt),\qquad
 P_n(t)=\sum_{p\le n,\ p\ {\rm prime}}\log(p)e(pt).
\]
令 \(A_n\) 为所有 \(|t-a/q-z|\le105/(qn)\) 的弧的并，其中 \(1\le q\le105,\ 0\le a<q,\ \gcd(a,q)=1,\ z\in\mathbb Z\)。次弧为 \([0,1]\setminus A_n\)，并记
\[
 J_n(F)=\Re\int_{[0,1]\setminus A_n} F_n(t)^2 e(-nt)\,dt.
\]

| 最早可核实来源，台北时间 | 精确结果 | 当前状态 |
|---|---|---|
| 2026-11-29 17:21:52，私有工作提交 34c3f87266060515a024fc2b723b6dcd0debf334 | 对每个自然数 \(4\cdot10^{18}<n\le10^{19}\)，有 \(J_n(S)\ge J_n(P)-n/500000\)。同一文件中另有条件推论。在原第一段 \(30\mid n,\ n<e^{e^{19/5}}\) 下，如有 \(J_n(P)\ge-899999n/500000\)，则 \(J_n(S)\ge-9n/5\)。 | 本地原证与后来正式的无条件版本共享证明主体。该工作提交未出现为主分支中的 Taskfc46… 源文件。公开讨论 6345 陈述比较和余下前提。 |
| 2026-11-29 17:43:56，拆题提交 838d0e831039530c658c05219bf50c26afbfbac9 | Cut1e86e3ade979b3862728d0b2 接受两个假设，即完整范围的单侧损失界，以及原第一段带整除和指数封顶条件的纯素数下界。叠加给 \(J_n(S)\ge-9n/5\)。纯素数前提在此文件是参数。 | 18:09:35 收到上游 clean-room Lean ACCEPTED。当前公开 GitHub main 有同一 Git blob aff03adfbc09bc07bd906ab1101489e809edfaa3。公开任务把此 cut 列为 live。 |
| 2026-11-29 18:11:33，无条件子命题提交 787830944f5b72480cede29593ebf31a84428f28 | Taskbeccd1cdb048569c46f2ba9f 正式登记无条件比较。包括所有自然数 \(4\cdot10^{18}<n\le10^{19}\)，无需 \(30\mid n\) 或额外的 \(e^{e^{19/5}}\) 假设。 | 18:14:35 收到上游 clean-room Lean ACCEPTED。当前公开 GitHub main 有同一 Git blob 64507af80482187cdab1997db17033329bff53c7。公开任务显示 proved=true、resolved=true。 |

这三条资料形成一项无条件比较、其较早工作版本，以及一项已验证的条件拆题。子任务 L-goldbach-cut-f236d8edb2e78cdbe38508ac 对应纯素数下界，公开状态为 proved=false、resolved=false。父任务 L-goldbach-cut-fc46cbd85d9332a71220e591 同样为 proved=false、resolved=false。PR 5063 是 nailaxi 对更早的父窗口按 \(10^{19}\) 拆段的已合入 PR。它不是上表中 F1Justin 拆纯素数条件的提交。 [已公开的比较证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/Cuts/Taskbeccd1cdb048569c46f2ba9f.lean) · [已公开的条件拆题](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/Cuts/Cut1e86e3ade979b3862728d0b2.lean) · [前序 PR 5063](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/5063)

## 无条件比较的证明

全圆积分是频率 \(n\) 的卷积系数。因为 \(\Lambda(k)\ge\mathbf1_{\{k\ {\rm prime}\}}\log k\ge0\)，故全圆的 \(S_n^2\) 与 \(P_n^2\) 的实部系数之差非负。只需控制从全圆扣除的主弧积分差。令 \(U_n=S_n-P_n\)。已有显式 \(\psi-\theta\) 界
\[
 \psi(n)-\theta(n)\le(\log4)\sqrt n+2n^{1/3}\log n
 \le \tfrac32\sqrt n,
\]
第二步用 \(\log n\le45,\ n^{1/6}\ge1000,\ \log4\le7/5\)。故 \(\|U_n\|_\infty\le(3/2)\sqrt n\)。

对每个分母至多 \(q\) 个通常格点，各弧长 \(210/(qn)\)，再计一个周期端点的长度，主弧测度至多 \(22500/n\)。Parseval 给 \(\int_0^1 |P_n|^2=\sum_{p\le n}(\log p)^2\le63n\)。在主弧使用 \(V\le 10V^2/n+n/40\) 得 \(\int_{\rm major}|P_n|\le1200\)。将这两个界代入 \(S_n^2-P_n^2=2P_nU_n+U_n^2\)，得到主弧误差至多 \(3600\sqrt n+50625\le n/500000\)。最后的不等式在 \(\sqrt n\ge2\cdot10^9\) 的全指定窗口成立。结合全圆非负，所需次弧比较即得。条件拆题只再用系数恒等式 \(899999/500000+1/500000=9/5\)。

来源中的全圆系数、连续 Parseval 与显式 \(\psi-\theta\) 界由上游团队提供。本项目的增量是把非负全圆差与显式固定 105 主弧误差合并。上游已有比较用的混合权重粗界不提供这里的纯素数下界。 [CircleCoefficient](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/c44d92839809c24791ac47ab896c4a77cb6af6d7/lean/Conjectures/Goldbach/CircleCoefficient.lean) · [ContinuousParseval](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/c44d92839809c24791ac47ab896c4a77cb6af6d7/lean/Conjectures/Goldbach/ContinuousParseval.lean) · [ExplicitPsiSubTheta](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/c44d92839809c24791ac47ab896c4a77cb6af6d7/lean/Conjectures/Goldbach/ExplicitPsiSubTheta.lean)

## 核验与归属

比较了本地派生文件、公开主分支的 Git blob 和任务台实际数据。两份 ACCEPTED 回执记录了上游隔离 Lean 核验，12 月 9 日没有额外重编 Lean。匿名读取任务页均返回 HTTP 200。公开讨论 6345 同样返回 200，标题、F1Justin 账号和 \(n/500000\) 记录可回读。早期快照曾在公开任务页反映验收前状态，故当前判断依据实时任务记录。私有原件仅作本地溯源，交付采用公开链接和上述证明摘要。 [已证明子任务](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-beccd1cdb048569c46f2ba9f) · [纯素数子任务](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-f236d8edb2e78cdbe38508ac) · [父任务及状态](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-fc46cbd85d9332a71220e591) · [公开讨论 6345](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6345)
