# Module Spec 06: Training Workflow

## Status
Frozen for MVP.

## Backed By
`DEC-003`, `DEC-005`, `DEC-009`, `DEC-010`

## Purpose
把预处理、风格原型、模型初始化、交替优化、日志、检查点与生成导出串成一个稳定的首版训练闭环。

## Frozen Workflow
1. 预处理源域与目标域训练数据
2. 离线计算并固定 `s_t`
3. 在源域上预训练语义分类器并在迁移阶段冻结
4. 初始化 `G/D`
5. 按 iteration 交替更新 `D` 和 `G`
6. 定期记录损失、保存三联图与检查点
7. 训练结束后批量生成目标域风格图像

## Update Order
- 先更新 `D`
- 再更新 `G`
- 首版默认 `d_steps=1`, `g_steps=1`

## Logging Contract
- iteration 级别记录基础损失
- 固定步数写日志
- epoch 级别保存图像对比
- 至少保存最新检查点与最佳生成器检查点

## Checkpoint Constraint
- 最佳模型不应依赖 FID 作为唯一准则
- 必须允许基于语义保持与风格对齐等任务相关指标选择模型

## Resource Hooks
- 允许后续增加 AMP
- 允许后续增加梯度裁剪
- 允许后续增加学习率调度器

