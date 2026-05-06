# Module Spec 04: Discriminator

## Status
Frozen for MVP.

## Backed By
`DEC-008`

## Purpose
判断输入 SES 图像是否来自真实目标域分布，为生成器提供对抗信号。

## Frozen Structure
- 类型：无条件 `PatchGAN`
- 损失：`LSGAN`
- 深度：约 `4-5` 个卷积块
- 目标：兼顾局部 patch 真实性与较大感受野下的全局频谱形态

## Input Contract
- 单张 SES 图像或批量 SES 图像
- 不接收风格向量作为必选输入

## Output Contract
- patch-level real/fake score map

## Design Constraints
- 首版不条件化
- 首版重点是训练稳定性而不是表达最强

## Optional Variant
- 条件判别器可作为后续扩展或消融

## Non-Goals
- 不把全局判别器设为首版默认
- 不在首版实现多判别器结构

