# Code Blueprint

## Project

- project_name: fault-style-transfer-research
- domain: industrial systems, mechanical systems, cross-domain fault diagnosis
- initial_idea: Restored the original theme around fault diagnosis, condition monitoring, cross-domain transfer, and style-transfer-inspired methods, then expanded it with rotating machinery and bearing scenarios plus broader transfer-learning cues to increase literature coverage.

## Module Graph

### Module Responsibilities

- **`data/preprocess`**: 加载原始振动/电流信号，重采样，滑动窗口切片，构建时频图输入（梅尔谱图，参考[P02]中sr=6000, hop_length=64, n_mels=33, n_FFT=2048参数）。支持源域（有标签）和目标域（无标签/极少标签）的并行预处理管道。
- **`models/encoders`**: 包含内容编码器（content encoder）和风格编码器（style encoder）。内容编码器提取故障类别语义（如[P04]中的CNN特征生成器结构），风格编码器提取工况风格特征（转速、负载等域标识）。两者均基于1D-CNN或2D-CNN（取决于输入格式）。
- **`models/generator`**: 条件生成器，接收内容编码和风格编码，通过AdaIN或SPADE等风格注入机制生成目标域风格的故障数据。借鉴[P05]中域映射函数的思想，但采用生成式模型实现显式数据翻译。
- **`models/discriminator`**: PatchGAN判别器，区分生成数据与真实目标域数据。支持多尺度判别以提升生成质量。
- **`models/classifier`**: 目标域故障分类器，在生成数据（+少量真实目标域标签数据）上训练。结构参考[P04]的LDANet分类头或[P15]的域对抗网络分类器。
- **`train/train_gan.py`**: 分阶段训练：内容编码器+分类器预训练、风格编码器预热、GAN联合训练（对抗损失+内容一致性损失+风格重建损失+分类任务损失）。
- **`eval/eval_metrics.py`**: 目标域准确率、宏平均F1、生成数据质量指标（FID、IS）、消融实验、小样本协议（1-shot/3-shot/5-shot）。

### Interfaces And Data Contracts

| 模块 | 输入 | 输出 | 关键数据契约 |
|------|------|------|-------------|
| `data/preprocess` | 原始信号文件（.mat/.csv），配置文件 | `source_loader`, `target_loader` | 窗口长度=1024，时频图尺寸=64×64，归一化到[-1,1] |
| `models/encoders` | 源域/目标域样本，域标签 | `content_code` (128-d), `style_code` (64-d) | 内容编码与风格编码正交约束（通过梯度反转层或互信息最小化） |
| `models/generator` | `content_code`, `style_code` | 生成的目标域样本 | 输出形状与输入一致（1D信号或2D时频图） |
| `models/discriminator` | 真实/生成的目标域样本 | 真/假概率，PatchGAN输出 | 输出为N×N概率图（PatchGAN），非单一标量 |
| `models/classifier` | 生成样本+少量真实目标域样本 | 故障类别概率 | 分类头输出维度=故障类别数（如4类：正常、内圈、外圈、滚动体） |
| `train/train_gan.py` | 配置字典，数据加载器 | 模型检查点，训练日志 | 损失权重：`λ_adv=1.0`, `λ_content=10.0`, `λ_style=5.0`, `λ_task=1.0` |

### Risks And Deferred Decisions

- **新颖性风险**：[P33]的元迁移学习、[P15]的域对抗网络、[P05]的域映射函数均与风格迁移有概念重叠。需在消融实验中明确证明生成式风格迁移相对于特征对齐方法的优势（特别是在极端少样本场景下）。
- **技术风险**：故障数据的“风格”（工况）与“内容”（故障类型）难以解耦。例如，[P02]中的梅尔谱图增强可能改变故障语义。需设计内容一致性损失（如循环一致性或感知损失）来缓解。
- **贡献度风险**：若生成数据效果仅与[P04]的LMMD子域对齐或[P31]的EBATN相当，则创新性不足。必须在小样本（<5样本/类）场景下展示显著优势。
- **证据薄弱环节**：当前笔记卡片[P01]-[P40]中无任何风格迁移（CycleGAN/StarGAN/UNIT）相关论文。需在代码原型完成后补充检索验证。
- **延迟决策**：最终骨干网络深度（ResNet18 vs. 自定义CNN）和风格编码维度（64 vs. 128）需通过初步实验确定。主要公开数据集（CWRU、XJTU-SY、PU）和源-目标任务划分待定。

## Prototype File Tree

### Prototype Tree

```text
07_code/prototype/
├── configs/
│   ├── default.yaml                    # 默认配置：数据路径、模型参数、训练超参
│   └── few_shot_protocol.yaml          # 小样本协议：1-shot/3-shot/5-shot设置
├── data/
│   ├── __init__.py
│   ├── dataset.py                      # 数据集类：CWRU、XJTU-SY加载器
│   ├── preprocess.py                   # 信号预处理：重采样、窗口切片、时频图转换
│   └── transforms.py                   # 数据增强：伽马校正（参考[P02]）、随机噪声注入
├── models/
│   ├── __init__.py
│   ├── encoders.py                     # ContentEncoder, StyleEncoder
│   ├── generator.py                    # ConditionalGenerator（含AdaIN/SPADE模块）
│   ├── discriminator.py                # PatchGANDiscriminator（多尺度）
│   └── classifier.py                   # TargetClassifier（1D-CNN或2D-CNN分类头）
├── train/
│   ├── __init__.py
│   ├── pretrain.py                     # 阶段1：内容编码器+分类器预训练
│   ├── train_gan.py                    # 阶段2：GAN联合训练（对抗+内容+风格+任务损失）
│   └── finetune.py                     # 阶段3：分类器微调（生成数据+少量真实目标域数据）
├── eval/
│   ├── __init__.py
│   ├── eval_metrics.py                 # 目标域准确率、宏F1、FID、IS
│   ├── eval_ablation.py                # 消融实验：移除风格/内容/任务约束
│   └── eval_few_shot.py                # 小样本评估：1-shot/3-shot/5-shot协议
├── scripts/
│   ├── run_train.py                    # 训练入口：分阶段执行pretrain→train_gan→finetune
│   └── run_eval.py                     # 评估入口：执行所有评估脚本并生成报告
├── checkpoints/                        # 模型检查点（自动生成）
│   ├── pretrain_content_encoder.pth
│   ├── pretrain_classifier.pth
│   ├── gan_generator.pth
│   ├── gan_discriminator.pth
│   └── finetune_classifier.pth
├── logs/                               # 训练日志（自动生成）
│   ├── pretrain_log.txt
│   ├── train_gan_log.txt
│   └── finetune_log.txt
└── artifacts/                          # 生成数据样本（自动生成）
    ├── generated_samples_epoch_10.png
    └── generated_samples_epoch_50.png
```

### File Responsibilities

| 文件路径 | 职责 |
|---------|------|
| `configs/default.yaml` | 数据路径（`data_root: ./data/raw`）、模型参数（`content_dim: 128`, `style_dim: 64`）、训练超参（`batch_size: 32`, `lr: 1e-4`）、损失权重（`lambda_adv: 1.0`, `lambda_content: 10.0`） |
| `configs/few_shot_protocol.yaml` | 小样本设置：`shots: [1, 3, 5]`, `ways: 4`, `episodes: 100` |
| `data/dataset.py` | 实现`CWRUDataset`和`XJTUYDataset`类，支持源域/目标域划分，返回`(signal, label, domain_id)`三元组 |
| `data/preprocess.py` | 函数`load_signal(path)`、`resample(signal, target_sr=12000)`、`slice_windows(signal, window_len=1024, stride=512)`、`to_mel_spectrogram(signal, sr=12000, n_mels=64, n_fft=2048, hop_length=512)` |
| `data/transforms.py` | 类`GammaCorrection(gamma=0.5)`（参考[P02]）、`AddNoise(snr_db=20)`、`Normalize(mean=0.0, std=1.0)` |
| `models/encoders.py` | `ContentEncoder`: 4层1D-CNN（通道数[64,128,256,512]）+ 全局平均池化 + 全连接层(512→128)；`StyleEncoder`: 4层1D-CNN（通道数[32,64,128,256]）+ 全连接层(256→64) |
| `models/generator.py` | `ConditionalGenerator`: 解码器结构（上采样+卷积），通过AdaIN层注入风格编码，输出与输入同形状 |
| `models/discriminator.py` | `PatchGANDiscriminator`: 5层卷积（通道数[64,128,256,512,1]），输出30×30概率图 |
| `models/classifier.py` | `TargetClassifier`: 3层1D-CNN（通道数[64,128,256]）+ 全局平均池化 + 全连接层(256→num_classes) |
| `train/pretrain.py` | 在源域数据上训练内容编码器和分类器，使用交叉熵损失，保存检查点到`checkpoints/pretrain_*.pth` |
| `train/train_gan.py` | 联合训练GAN：对抗损失（LSGAN）、内容一致性损失（L1）、风格重建损失（MSE）、分类任务损失（交叉熵），每10个epoch保存生成样本到`artifacts/` |
| `train/finetune.py` | 使用生成数据+少量真实目标域数据微调分类器，学习率衰减为预训练的1/10 |
| `eval/eval_metrics.py` | 计算目标域准确率、宏F1、FID（生成数据与真实目标域数据分布距离）、IS（生成数据多样性） |
| `eval/eval_ablation.py` | 分别移除风格约束、内容约束、任务约束，报告各变体的目标域准确率 |
| `eval/eval_few_shot.py` | 在1-shot/3-shot/5-shot设置下运行评估，报告平均准确率和标准差 |
| `scripts/run_train.py` | 解析命令行参数（`--config`, `--stage`），按顺序调用`pretrain.py`→`train_gan.py`→`finetune.py` |
| `scripts/run_eval.py` | 加载最佳检查点，依次执行`eval_metrics.py`、`eval_ablation.py`、`eval_few_shot.py`，输出汇总报告 |

### Config And Artifact Anchors

- **配置锚点**：`configs/default.yaml` 中的 `data_root` 指向原始数据目录（如 `./data/raw/CWRU`），`checkpoint_dir` 指向 `./checkpoints/`，`log_dir` 指向 `./logs/`，`artifact_dir` 指向 `./artifacts/`。
- **检查点位置**：`checkpoints/pretrain_content_encoder.pth`、`checkpoints/pretrain_classifier.pth`、`checkpoints/gan_generator.pth`、`checkpoints/gan_discriminator.pth`、`checkpoints/finetune_classifier.pth`。
- **生成数据样本**：`artifacts/generated_samples_epoch_{epoch}.png`，每10个epoch保存一次，展示源域→目标域翻译效果。
- **日志文件**：`logs/pretrain_log.txt`、`logs/train_gan_log.txt`、`logs/finetune_log.txt`，记录损失曲线和评估指标。

## Training Workflow

### Training Stages

1. **阶段1：内容编码器+分类器预训练**
   - 输入：源域有标签数据
   - 损失：交叉熵损失 `L_ce = -Σ y_true * log(y_pred)`
   - 优化器：Adam，lr=1e-4，权重衰减=1e-5
   - 训练轮数：50 epochs
   - 输出：`checkpoints/pretrain_content_encoder.pth`、`checkpoints/pretrain_classifier.pth`
   - 验证：每5个epoch在源域验证集上计算准确率，若连续5个epoch不提升则早停

2. **阶段2：GAN联合训练**
   - 输入：源域有标签数据 + 目标域无标签数据
   - 损失组合：
     - 对抗损失：`L_adv = E[log D(x_target)] + E[log(1 - D(G(z_content, z_style)))]`（LSGAN变体）
     - 内容一致性损失：`L_content = ||E_content(G(z_content, z_style)) - z_content||_1`
     - 风格重建损失：`L_style = ||E_style(G(z_content, z_style)) - z_style||_2^2`
     - 分类任务损失：`L_task = -Σ y_true * log(C(G(z_content, z_style)))`
   - 总损失：`L_total = λ_adv * L_adv + λ_content * L_content + λ_style * L_style + λ_task * L_task`
   - 优化器：Adam（生成器lr=2e-4，判别器lr=1e-4），β1=0.5，β2=0.999
   - 训练轮数：100 epochs
   - 输出：`checkpoints/gan_generator.pth`、`checkpoints/gan_discriminator.pth`
   - 生成样本保存：每10个epoch保存到`artifacts/generated_samples_epoch_{epoch}.png`

3. **阶段3：分类器微调**
   - 输入：生成的目标域风格数据 + 少量真实目标域标签数据（1-shot/3-shot/5-shot）
   - 损失：交叉熵损失 `L_ce`
   - 优化器：SGD，lr=1e-5（预训练学习率的1/10），动量=0.9
   - 训练轮数：20 epochs
   - 输出：`checkpoints/finetune_classifier.pth`
   - 验证：每2个epoch在目标域测试集上计算准确率

### Runtime Entry Points

- **训练入口**：`python scripts/run_train.py --config configs/default.yaml --stage all`
  - `--stage` 参数可选 `pretrain`、`gan`、`finetune`、`all`（顺序执行三个阶段）
  - 示例：`python scripts/run_train.py --config configs/default.yaml --stage pretrain` 仅执行阶段1
- **评估入口**：`python scripts/run_eval.py --config configs/default.yaml --checkpoint checkpoints/finetune_classifier.pth`
  - 自动加载最佳检查点，执行所有评估脚本
  - 输出汇总报告到 `logs/eval_report.txt`

### Logging Checkpoints And Failure Gates

- **日志记录**：每个阶段使用Python `logging` 模块，日志级别设为INFO，同时输出到控制台和日志文件。每1个epoch记录损失值，每5个epoch记录验证集准确率。
- **检查点保存**：每个阶段训练完成后保存最终检查点。阶段2中每10个epoch保存生成器检查点（用于生成样本可视化）。
- **失败门控**：
  - **阶段1门控**：若预训练准确率 < 80%（源域验证集），则终止训练并输出警告“源域分类器未收敛，请检查数据质量或模型结构”。
  - **阶段2门控**：若生成器损失连续10个epoch不下降，则触发早停并保存当前最佳检查点。
  - **阶段3门控**：若微调后目标域准确率 < 预训练分类器直接迁移的准确率（即零样本基线），则输出警告“生成数据未提升诊断性能，建议调整风格迁移损失权重”。
- **失败恢复**：每个阶段支持从检查点恢复训练（`--resume` 参数），自动加载最新检查点并继续训练。

## Evaluation Script Checklist

### Evaluation Scripts

| 脚本 | 功能 | 输入 | 输出 |
|------|------|------|------|
| `eval/eval_metrics.py` | 计算目标域准确率、宏F1、FID、IS | 检查点路径、测试数据加载器 | 打印指标到控制台，保存到`logs/eval_metrics.txt` |
| `eval/eval_ablation.py` | 消融实验：移除风格约束/内容约束/任务约束 | 检查点路径、配置字典 | 打印各变体准确率对比表，保存到`logs/ablation_results.txt` |
| `eval/eval_few_shot.py` | 小样本评估：1-shot/3-shot/5-shot | 检查点路径、小样本协议配置 | 打印各shot设置的平均准确率和标准差，保存到`logs/few_shot_results.txt` |

### Metrics And Tables

- **主要指标**：
  - 目标域准确率（Accuracy）：`accuracy = (TP + TN) / (TP + TN + FP + FN)`
  - 宏平均F1（Macro-F1）：`macro_f1 = (1/C) * Σ F1_c`，其中C为故障类别数
  - FID（Fréchet Inception Distance）：衡量生成数据与真实目标域数据分布的距离，越低越好
  - IS（Inception Score）：衡量生成数据的多样性和质量，越高越好

- **输出表格格式**（示例，保存到`logs/eval_metrics.txt`）：
  ```
  ========================================
  Evaluation Results - Transfer Task: CWRU_1797rpm → CWRU_1772rpm
  ========================================
  Accuracy: 92.34%
  Macro-F1: 0.9123
  FID: 45.67
  IS: 3.21
  ========================================
  ```

- **消融实验表格**（保存到`logs/ablation_results.txt`）：
  ```
  ========================================
  Ablation Study - Transfer Task: CWRU_1797rpm → CWRU_1772rpm
  ========================================
  Variant                          Accuracy    Macro-F1
  Full Model (Ours)                92.34%      0.9123
  w/o Style Constraint             85.21%      0.8345
  w/o Content Constraint           78.45%      0.7621
  w/o Task Constraint              88.12%      0.8702
  ========================================
  ```

### Ablations And Baselines

- **基线方法**（需在`eval/eval_ablation.py`中实现或调用外部评估）：
  - **直接迁移**：源域预训练分类器直接应用于目标域（零样本基线）
  - **域适应基线**：[P04]的LDANet（LMMD子域对齐）、[P15]的域对抗网络（DANN）、[P31]的EBATN（能量对抗网络）
  - **数据增强基线**：[P02]的梅尔谱图+伽马校正增强
  - **仿真数据基线**：[P03]的机理仿真数据生成（若可用）

- **消融实验**（在`eval/eval_ablation.py`中实现）：
  - **移除风格约束**：将风格编码固定为随机噪声，验证风格迁移的必要性
  - **移除内容约束**：移除内容一致性损失，验证故障语义保留的重要性
  - **移除任务约束**：移除分类任务损失，验证任务驱动训练的有效性

- **小样本协议**（在`eval/eval_few_shot.py`中实现）：
  - 设置：1-shot/3-shot/5-shot，4-way分类（正常、内圈故障、外圈故障、滚动体故障）
  - 每个设置运行10次，报告平均准确率和标准差
  - 输出示例（保存到`logs/few_shot_results.txt`）：
    ```
    ========================================
    Few-Shot Evaluation - Transfer Task: CWRU_1797rpm → CWRU_1772rpm
    ========================================
    1-shot: 78.45% ± 3.21%
    3-shot: 85.67% ± 2.45%
    5-shot: 89.12% ± 1.98%
    ========================================
    ```

- **预期输出**：所有评估脚本的输出应汇总到`logs/eval_report.txt`，包含任务描述、所有指标、消融对比表和小样本结果。报告应明确指出方法相对于基线的提升幅度（如“相比LDANet提升5.2%准确率”）。

## Open Questions

- Final backbone depth and style-code dimension still need validation.
- Need to finalize the primary public datasets and source-target task splits.
