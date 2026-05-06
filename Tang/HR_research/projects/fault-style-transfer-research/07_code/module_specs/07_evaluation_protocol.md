# Module Spec 07: Evaluation Protocol

## Status
Frozen for MVP.

## Backed By
`DEC-010`, `DEC-011`, `DEC-012`

## Purpose
用“生成 -> 扩充 -> 诊断 -> 真实目标域评估”的闭环验证生成数据是否真正提升目标域诊断性能。

## Frozen Three-Stage Pipeline
1. `generate_for_evaluation.py`
   批量生成目标域风格图像
2. `train_evaluate_diagnoser.py`
   在不同训练集策略下训练独立诊断 CNN 并评估
3. `generate_report.py`
   汇总 JSON/CSV/图表和关键结论

## Training Set Strategies
- `only_source`
- `only_generated`
- `augment_source`

主实验默认聚焦 `augment_source`。

## Frozen Metrics
- 主指标：`Accuracy`, `Macro-F1`
- 详细分析：每类 precision / recall / F1、混淆矩阵
- 辅助分析：可视化、对照实验、必要时有限度报告 FID

## Isolation Rule
- `target_test` 必须在以下阶段全部隔离：
  - 风格原型计算
  - 生成器训练
  - 扩充训练集构建

## Repeatability Rule
- 支持固定随机种子
- 支持多次重复运行
- 最终报告平均值与标准差

## Non-Goals
- 不把生成图像的视觉观感当成主结论
- 不把目标域测试集混入风格统计或训练阶段

