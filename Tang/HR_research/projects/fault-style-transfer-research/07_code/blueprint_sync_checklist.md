# Blueprint Sync Checklist

## Goal
这份清单用于解决最初暴露出来的问题：会话期间确认过的细节容易停留在对话里，却没有被回填到 `code_blueprint.md`。

每次 code-stage 对话结束后，至少过一遍下面的清单。

## Step 1: Identify New Decisions
- 用户是否明确说了“保留 / 采纳 / 建议整体保留 / 作为主线保留”？
- 是否出现了新的默认值、阈值、文件名、目录调整、训练顺序或评估规则？
- 是否有旧设计被明确降级为“可选 / 消融 / 备选 / 后续扩展”？

如果以上任意一项为“是”，先更新 `decision_log.md`，不要直接只改总览页。

## Step 2: Update Module Specs
检查新决策影响了哪些模块，并回填到对应规格页：

- 预处理与数据契约：`module_specs/01_preprocessing.md`
- 风格原型：`module_specs/02_style_vector.md`
- 生成器：`module_specs/03_generator.md`
- 判别器：`module_specs/04_discriminator.md`
- 损失：`module_specs/05_losses.md`
- 训练流程：`module_specs/06_training_workflow.md`
- 评估协议：`module_specs/07_evaluation_protocol.md`

## Step 3: Update Blueprint Overview
以下内容变化时，必须同步改 `code_blueprint.md`：

- 冻结默认值列表
- 项目文件树
- 端到端流程
- 追溯索引
- 当前开放问题

## Step 4: Check For Silent Drift
重点排查下面几类“最容易忘记回填”的细节：

- 默认值被收紧了，但总览页还写着更早的宽泛版本
- 某项设计降级为“可选扩展”，但蓝图仍把它写成核心
- 某个目录结构变了，但文件树没更新
- 训练或评估阶段新增了隔离要求、重复实验要求、日志要求
- 图像保存规范与训练张量规范混在一起

## Step 5: Mark Open Items Explicitly
如果某个问题还没冻结，不要让它悬空在对话里，应写进 `code_blueprint.md` 的 “Current Open Items”：

- 仍待定的默认骨干网络
- 仍待定的检查点评分规则
- 仍待定的频带列表
- 仍待定的数据集适配契约

## Current Known Gaps Before Coding
截至当前蓝图增强版本，下面这些点仍属于“可以继续细化，但不应假装已经冻结”的项目：

- 诊断 CNN 首版默认骨干尚未在小型 CNN 与 ResNet-18 之间彻底冻结
- 最佳生成器检查点的综合评分公式尚未写死
- 频谱一致性损失的关键频带配置仍需按数据集具体化
- 原始数据解析层还缺每个数据集的字段映射示例

## Exit Condition
只有当以下四项都完成，才算一次同步完成：

- `decision_log.md` 已新增或确认无需新增条目
- 受影响的 `module_specs/*.md` 已更新
- `code_blueprint.md` 已同步总览、默认值和文件树
- 本清单中的 “Current Known Gaps” 已确认没有遗漏新增项

