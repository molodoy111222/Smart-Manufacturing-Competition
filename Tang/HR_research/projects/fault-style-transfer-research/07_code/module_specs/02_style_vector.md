# Module Spec 02: Style Vector

## Status
Frozen for MVP, extensible by mode.

## Backed By
`DEC-005`, `DEC-006`

## Purpose
从目标域 SES 图像中计算一个轻量、可广播、可追溯的风格统计原型 `s_t`，并约定它如何进入生成器。

## Frozen Definition
- 首版风格原型为 `s_t=[μ_t, σ_t]`
- 统计对象为目标域训练图像，而不是目标域测试图像
- 默认接口保留 `mode='global'`

## Input Contract
- `target_train_images`
  来自预处理阶段，且必须与测试集隔离
- `metadata`
  用于记录统计来源

## Output Contract
- `target_style_vector`
- 更新后的 metadata
  至少记录统计模式、数据范围、统计值与生成时间

## Injection Contract
- 风格向量先经过轻量 MLP 编码为 `style_embedding`
- `style_embedding` 默认进入 AdaIN 路径
- 备选方案是将扩展后的风格向量与输入或中间特征拼接

## Non-Goals
- 首版不引入复杂可训练风格编码器
- 首版不把局部区域统计、多频带统计写成默认

## Extension Hooks
- `mode='band'`
- `mode='multi_scale'`
- 更细粒度的局部区域风格描述

