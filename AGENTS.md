# 研究计算

在本工作区操作时，Mac 用于编辑、轻量检查及远程监看。Lean、整行高精度计算、长时间符号运算和批量复算在 Kanako 上串行运行。任务中断后先查询远端单元状态；远端不可用时继续做本地轻量工作。

当前研究使用[Kanako 运行入口](research/phase-nine/run_on_kanako.py)和[已实际验证的资源限额](research/phase-nine/AGENTS.md)。这些约束也适用于受托代理。
