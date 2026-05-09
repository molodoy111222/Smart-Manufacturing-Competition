# Decision Log

## Usage
本文件用于记录已经被明确“采纳 / 保留 / 收紧”的设计结论。后续如果同一主题被修改，应新增条目并在 `supersedes` 中指向被替代的决策，而不是直接覆盖旧条目。

建议字段含义如下：

- `status`：`adopted` / `refined` / `superseded`
- `topic`：当前决策处理的主题
- `decision`：最终保留的实现结论
- `rationale`：保留它的理由
- `affects`：影响到的蓝图区域、模块或文件
- `sources`：来源会话或文档锚点
- `supersedes`：若有替代关系则写旧决策号，否则写 `none`

## DEC-001
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Top-level research route
- `decision`: 冻结为 `SES-StyleGAN` 路线，即“SES图像 + 目标域统计原型 + 条件GAN风格迁移 + 生成扩充 + 目标域诊断评估”。
- `rationale`: 该路线同时满足主表征固定、风格注入轻量化、内容保持聚焦语义与频谱、评估以诊断性能为主四项收紧要求。
- `affects`: `code_blueprint.md`, all module specs
- `sources`: `06_ideation/route_refinement.md`, `09_session/session_log.md @ 2026-04-13T08:41:33`
- `supersedes`: none

## DEC-002
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Main image representation
- `decision`: 主表征固定为 `SES`，`EMSE/CWT/GAF` 等不进入首版主线，只作为对照或辅助分析。
- `rationale`: SES 与故障特征频率联系更直接，物理可解释性更强。
- `affects`: preprocessing, evaluation protocol, writing alignment
- `sources`: `06_ideation/route_refinement.md`, `07_code/live_code_dialogue.md @ 2026-04-13T08:37:16`
- `supersedes`: none

## DEC-003
- `status`: adopted
- `date`: 2026-04-13
- `topic`: SES preprocessing defaults
- `decision`: 预处理默认采用窗口长度 `1024`、重叠率 `50%`、频率裁剪参数化、图像尺寸 `224x224`，并保留 `128x128` 选项。
- `rationale`: 在样本数量、局部平稳性、实现复杂度和主流 CNN/GAN 兼容性之间取得平衡。
- `affects`: `core/preprocessor.py`, `configs/dataset_config.yaml`, preprocessing spec
- `sources`: `07_code/code_refinement_notes.md @ 2026-04-13T08:50:50`, `07_code/live_code_dialogue.md @ 2026-04-13T08:50:50`
- `supersedes`: none

## DEC-004
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Preprocessing storage contract
- `decision`: 图像保存与训练归一化分离；落盘图像保留可视化友好的 SES 灰度图，同时写出 metadata；训练时再做张量标准化。
- `rationale`: 既保留可视化与复现实验所需的中间产物，又避免把训练专用标准化污染到数据资产层。
- `affects`: preprocessing outputs, dataset loader, training spec
- `sources`: `07_code/code_refinement_notes.md @ 2026-04-13T08:50:50`
- `supersedes`: none

## DEC-005
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Style prototype definition
- `decision`: 首版风格原型定义为目标域 SES 图像的全局均值与标准差 `s_t=[μ_t, σ_t]`，并保留 `mode='global'` 扩展位。
- `rationale`: 作为最小可行实现足够轻量，且与目标域统计原型的研究叙事完全一致。
- `affects`: `core/style_vector.py`, training input contract, style spec
- `sources`: `06_ideation/route_refinement.md`, `07_code/code_refinement_notes.md @ 2026-04-13T08:53:20`
- `supersedes`: none

## DEC-006
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Style injection
- `decision`: 风格注入默认采用 `轻量MLP + AdaIN`；“风格向量扩展后拼接输入或中间特征”只保留为可切换备选实现。
- `rationale`: AdaIN 更适合做目标域统计风格调制，但仍需保留一个更简单的稳定性对照方案。
- `affects`: generator design, model config, ablation protocol
- `sources`: `07_code/code_refinement_notes.md @ 2026-04-13T08:53:20`, `07_code/live_code_dialogue.md @ 2026-04-13T08:53:20`
- `supersedes`: none

## DEC-007
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Generator structure
- `decision`: 生成器默认采用 `U-Net 主干 + 瓶颈残差块 + 分层 AdaIN`，共享 style embedding，但各解码层使用独立映射头生成各自 AdaIN 参数。
- `rationale`: 在保留 SES 图像局部结构与全局频谱分布之间更稳妥，也兼顾表达能力与实现复杂度。
- `affects`: `models/generator.py`, `configs/train_config.yaml`, generator spec
- `sources`: `07_code/code_refinement_notes.md @ 2026-04-13T08:55:51`, `07_code/code_refinement_notes.md @ 2026-04-13T09:11:24`
- `supersedes`: none

## DEC-008
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Discriminator structure
- `decision`: 判别器默认采用 `无条件 PatchGAN + LSGAN`；条件判别器只作为后续扩展。
- `rationale`: 首版主线优先保证训练稳定性，不把风格向量再次送入判别器。
- `affects`: `models/discriminator.py`, adversarial loss, training loop
- `sources`: `07_code/code_refinement_notes.md @ 2026-04-13T08:58:07`
- `supersedes`: none

## DEC-009
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Loss design
- `decision`: 首版总损失固定为 `L_adv + L_style + L_cls + L_spec`，不把 `cycle loss` 写成核心组件；默认强调 `L_adv/L_style/L_cls`，`L_spec` 为辅助。
- `rationale`: 这样更贴近“目标域风格迁移 + 故障语义保持 + 关键频带保护”的方法主线。
- `affects`: `core/trainer.py`, `module_specs/05_losses.md`, training config
- `sources`: `06_ideation/route_refinement.md`, `07_code/code_refinement_notes.md @ 2026-04-13T09:07:48`
- `supersedes`: none

## DEC-010
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Training workflow
- `decision`: 先离线固定风格原型，再预训练并冻结语义分类器，然后按 iteration 交替更新 `D` 和 `G`，训练结束后批量生成目标风格图像进入后续诊断阶段。
- `rationale`: 先追求首版可复现性和稳定性，不引入在线风格更新或复杂多步优化策略。
- `affects`: `core/trainer.py`, `scripts/train.py`, checkpoint/logging strategy
- `sources`: `07_code/code_refinement_notes.md @ 2026-04-13T09:03:36`, `07_code/code_refinement_notes.md @ 2026-04-13T09:14:54`
- `supersedes`: none

## DEC-011
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Evaluation protocol
- `decision`: 评估采用三段式闭环：`generate_for_evaluation.py`、`train_evaluate_diagnoser.py`、`generate_report.py`；主训练集策略是 `augment_source`，主指标是真实目标域测试集上的 `Accuracy` 和 `Macro-F1`。
- `rationale`: 生成图像的价值必须通过目标域诊断性能提升来验证，而不是只看图像观感。
- `affects`: `core/evaluator.py`, evaluation spec, report generation
- `sources`: `07_code/code_refinement_notes.md @ 2026-04-13T09:17:27`
- `supersedes`: none

## DEC-012
- `status`: adopted
- `date`: 2026-04-13
- `topic`: Final filesystem organization
- `decision`: 工程结构采用顶层 `models/` 与 `core/` 分离、`evaluation/metrics.py` 从通用工具中独立出来的版本。
- `rationale`: 模型定义、流程控制、评估指标三者职责更清晰，后续扩展不易互相污染。
- `affects`: file tree, code layout, implementation planning
- `sources`: `09_session/session_log.md @ 2026-04-13T09:21:04`, `09_session/session_log.md @ 2026-04-13T09:23:45`
- `supersedes`: none

