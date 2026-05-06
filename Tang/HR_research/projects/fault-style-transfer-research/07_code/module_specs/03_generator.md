# Module Spec 03: Generator

## Status
Frozen for MVP.

## Backed By
`DEC-006`, `DEC-007`

## Purpose
接收源域 SES 图像与目标域风格原型，生成具有目标域风格但尽量保持原始故障语义与关键频谱结构的 SES 图像。

## Frozen Structure
- 主干：`U-Net`
- 瓶颈：少量残差块
- 风格注入：各主要解码块后采用分层 `AdaIN`
- 风格路径：`[μ_t, σ_t] -> lightweight MLP -> shared style embedding -> per-layer heads`
- 输出激活：`Tanh`

## Input Contract
- `I_s`
  源域 SES 图像
- `s_t`
  目标域风格原型，支持广播到 batch

## Output Contract
- `I_gen`
  目标域风格化 SES 图像

## Design Constraints
- 风格注入不能只放在单层，需逐层影响生成过程
- 最终输出层前不应再使用 AdaIN 过度扰动灰度分布
- 图像落盘范围与训练张量归一化范围必须在代码实现中显式区分

## Optional Variant
- 拼接式注入作为备选消融

## Non-Goals
- 不把纯 ResNet 生成器设为首版默认
- 不在首版引入复杂多风格编码器

