# Module Spec 05: Losses

## Status
Frozen for MVP.

## Backed By
`DEC-009`

## Purpose
把“目标域真实性、风格对齐、故障语义保持、关键频谱结构保持”四个目标统一为可配置的训练损失集合。

## Frozen Loss Set
- `L_adv`
  基于 `LSGAN`
- `L_style`
  让生成图像的统计量靠近 `s_t`
- `L_cls`
  通过源域预训练且冻结的分类器约束故障语义不变
- `L_spec`
  对关键频带能量或其轻量近似表示进行一致性约束

## Total Loss
`L_total = λ_adv * L_adv + λ_style * L_style + λ_cls * L_cls + λ_spec * L_spec`

## Frozen Constraints
- 不把 `cycle loss` 写成首版核心
- 默认权重强调 `L_adv/L_style/L_cls`
- `L_spec` 为辅助约束，且频带配置必须参数化

## Non-Goals
- 不在首版做复杂频域重建
- 不依赖目标域标签定义损失

## Extension Hooks
- 动态权重调度
- 更细粒度的频带定义
- 条件判别器带来的对抗目标升级

