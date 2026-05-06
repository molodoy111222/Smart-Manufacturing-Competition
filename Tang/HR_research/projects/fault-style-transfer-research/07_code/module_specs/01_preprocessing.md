# Module Spec 01: Preprocessing

## Status
Frozen for MVP.

## Backed By
`DEC-002`, `DEC-003`, `DEC-004`

## Purpose
把源域与目标域的原始一维振动信号统一转换为二维 SES 灰度图像，并沉淀出后续训练可直接消费的数据资产与元数据。

## Inputs
- 原始振动信号文件
  支持策略由具体实现决定，但蓝图层默认考虑 `mat / csv / npy / npz`
- 数据集划分信息
  至少需要区分 `source_train / target_train / target_test`
- 预处理配置
  窗口长度、步长/重叠率、采样率、频率裁剪范围、图像尺寸、缩放方式

## Outputs
- `source_images`
- `source_labels`
- `target_train_images`
- `target_test_images`
- `metadata`

## Frozen Defaults
- 窗口长度默认 `1024`
- 重叠率默认 `50%`
- 频率裁剪不写死，必须参数化
- 图像尺寸默认 `224x224`
- 允许 `128x128` 作为对照配置

## Processing Contract
1. 原始信号按滑动窗口切片
2. 每个片段执行 SES 主流程
   希尔伯特包络 -> FFT -> 幅值平方 -> 有效频带裁剪
3. 一维 SES 曲线先做样本内稳健缩放
4. 再映射为固定尺寸二维灰度图
5. 落盘图像与训练时张量标准化分离
6. 同时写出 metadata，记录所有关键配置

## Metadata Must Include
- 数据集名称
- source / target 划分来源
- 窗口长度与步长
- 采样率
- 频率裁剪范围
- 图像尺寸
- 缩放方式
- 风格原型来源数据范围

## Non-Goals
- 不在这一层定义训练时的张量标准化
- 不在这一层计算最终损失
- 不在这一层引入 EMSE/CWT 作为主表征

## Extension Hooks
- 更细粒度的频带裁剪策略
- 更复杂的 SES 图像铺展方式
- 多数据集适配器

