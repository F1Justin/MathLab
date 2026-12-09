# 已刊定理的内核证据

此处核对 Lean 终点、发表稿陈述和历史运行输入。重跑的是两项有限验收。第 46 速度的整数核验器得到 578 个加权探测点、容量下界 \(2113/96\)，取整为 23 条轨道。第 18420 行的源码包通过全部 872 个 Lean 输入及固定依赖的 SHA-256 检查。内核接受与公理范围取对应的历史回执。另逐字节核对了 WT 和连续速度跑者的正式源码及工具链清单。[本次 Kanako 回执](kanako-formal-crosscheck.log) · [逐定理台账](../../index/RESULTS.md)

## 逐项对应

| 结果 | 对应声明及范围 |
| --- | --- |
| 确定性偶窗的剖面匹配 | `MathLab.WT.Witness.matched_profile_sequence` 用同一序列给出非负自相关、合法覆盖、两个实际成本的收敛、自相关的两种范数收敛、反射扩展覆盖的全线一致收敛。11 月 29 日发表版还有覆盖的 \(L^1\) 收敛及有理网格约束，取书面证明。 |
| WT 可实现成本对与下确界 | `MathLab.WT.actual_cost_closures_equal`、`MathLab.WT.all_infima_equal`、`MathLab.WT.smooth_infimum_eq` 覆盖光滑对的实际成本闭包以及四类下确界的相等。数值 \(4\sqrt2/3\) 由 Akwei–Williams 的解析结果识别。有理网格成本闭包取论文证明。 |
| 通用有理 WT 下界及原始六原子比较 | `MathLab.WT.Witness.universal_product_lower` 证明 \(495709/562500\) 下界。`MathLab.WT.Certificate.certified_witness`、`budgets_below_appendix_A3` 验证一组指定的单有符号偶窗，两个预算各低于 Carter–O’Bryant–Tao v1 附录 A.3 的原有理预算。该比较与宽七证书是不同的有限输入。 |
| 第 18420 行 | `MathLab.PhaseTen.Counterexample.row18420_laguerre`、`row18420_not_splits` 核验从标号集合划分定义出发在 \(-60293/125000\) 的严格不等式及不全分裂。首败极小性、恰一对非实根及论文的 \(-41/85\) 不等式各有单独证据。 |
| 原始行速度截止 46 | `MathLab.Mass46.sharp_minimum` 覆盖整个连续原始行试验。收费轨允许任意实仿射相位参数。未改相位的更大偶速可免费辅助。内核逐块核验容量，原 23 条零相位偶轨达到等号。 |
| 476 人构造 | `MathLab.ScaleRule.certificate476` 证实固定的合成配置覆盖所有实时间。`MathLab.Packing476.exists_cover` 把同一实例写成分母为 1924 的有理相位。十六配方的全参数计数与渐近界沿原论文证明。 |
| 连续速度跑者、固定 57 人种子 | `sharp_phase_neighbourhood` 与 `odd_order_phase_neighbourhood` 都有完整 Lean 和 NanoDa 接受。固定 57 人种子的 `optimum_on_circle`、`attained_by` 及 `barrier_under_perturbations` 对应最优值、一个达到相位及稳定下界。唯一速度和全部最优相位由整数枚举核验。 |

[WT 声明与源码](../../../formal-wt/README.md) · [WT 内核验收](../../../formal-wt/verification/profile-export-kernel.log) · [18 个 WT 公理回执](../../../formal-wt/verification/official-axioms.log) · [发表版剖面定理](../../../papers/editions/even-windows/single-even-window.tex#L49)

[Carter–O’Bryant–Tao 原始六原子输入](https://arxiv.org/html/2610.36207v1#A1.SS3) · [Akwei–Williams 的尖锐值](https://zenodo.org/records/24326518) · [第 18420 行的公开源包](../../../certificates/partitions/row18420-kernel/README.md) · [行证书原始审查](../../phase-ten/verification/row18420-review.md)

[速度 46 形式化](../../../certificates/primitive-row-46/README.md) · [兼容替换的 476 人证据](../../../papers/runners/compatible-replay/lean/README.md) · [连续速度的双内核回执](../../../papers/phases/reproduction/lean-verification.log) · [固定种子的连续相位证明](../../../formal/README.md)
