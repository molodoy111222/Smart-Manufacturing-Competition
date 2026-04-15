# Code Blueprint

## Module Graph
```mermaid
graph TD
    subgraph A [数据准备]
        A1[原始振动信号] --> A2[SES预处理模块];
        A2 --> A3[源域SES图像 I_s];
        A2 --> A4[目标域SES图像 I_t];
        A4 --> A5[风格向量计算模块];
        A5 --> A6[风格统计原型 s_t];
    end

    subgraph B [SES-StyleGAN 训练]
        A3 & A6 --> B1[生成器 G];
        B1 --> B2[生成图像 I_gen];
        A4 & B2 --> B3[判别器 D];
        B2 --> B4[故障语义分类器 C_cls];
        B2 & A3 --> B5[频谱一致性计算];
        B3 --> L_adv[对抗损失];
        B2 & A6 --> L_style[风格对齐损失];
        B4 --> L_cls[故障语义保持损失];
        B5 --> L_spec[频谱一致性损失];
        L_adv & L_style & L_cls & L_spec --> L_total[组合总损失];
        L_total -.->|更新| B1;
        L_total -.->|更新| B3;
    end

    subgraph C [诊断模型训练与评估]
        A3 & B2 --> C1[训练集扩充];
        C1 --> C2[诊断模型训练];
        C2 --> C3[诊断模型 M];
        A4 --> C4[目标域测试集];
        C3 & C4 --> C5[性能评估];
        C5 --> Acc[准确率/宏F1];
        C5 --> CM[混淆矩阵];
    end

    A2 -.->|依据[P40]| A3;
    A5 -.->|启发自[P28]| A6;
    B3 -.->|基于[P15][P32]| L_adv;
    C5 -.->|遵循[P05][P35]| Acc;
```

## Prototype File Tree
```
fault-style-transfer-research/
├── configs/
│   ├── data_config.yaml          # 数据预处理参数（窗口长度、重叠率、图像尺寸、频率范围等）
│   ├── model_config.yaml         # 网络结构参数（生成器/判别器通道数、AdaIN层配置、MLP维度等）
│   └── train_config.yaml         # 训练超参数（学习率、损失权重λ、迭代次数、batch size等）
├── data/
│   ├── raw/                      # 存放原始数据集（如CWRU的.mat文件）
│   └── processed/                # 存放预处理后的数据
│       ├── ses_images/
│       │   ├── source_images.npy
│       │   ├── source_labels.npy
│       │   ├── target_images.npy
│       │   └── metadata.json     # 记录预处理参数，用于复现[基于代码对话细化]
│       └── style_vectors/
│           └── target_style_vector.npy  # 目标域风格统计原型 s_t = [μ_t, σ_t]
├── src/
│   ├── preprocessing/
│   │   ├── __init__.py
│   │   ├── compute_ses.py        # 核心SES计算函数，依据[P40]实现
│   │   ├── compute_style_prototype.py # 计算目标域全局统计原型，启发自[P28]
│   │   └── dataset_loader.py     # 加载并划分源域/目标域数据
│   ├── models/
│   │   ├── __init__.py
│   │   ├── generator.py          # 条件生成器（U-Net + AdaIN风格注入）
│   │   ├── discriminator.py      # 判别器（PatchGAN结构）
│   │   ├── style_injection.py    # 风格注入模块（含轻量MLP的AdaIN）
│   │   └── diagnostic_cnn.py     # 用于评估的标准诊断CNN（如ResNet）
│   ├── training/
│   │   ├── __init__.py
│   │   ├── losses.py             # 定义L_adv, L_style, L_cls, L_spec
│   │   ├── train_ses_stylegan.py # SES-StyleGAN主训练循环
│   │   └── train_diagnostic.py   # 诊断模型训练脚本
│   └── evaluation/
│       ├── __init__.py
│       ├── evaluate_diagnosis.py # 在目标域测试集上评估诊断性能
│       ├── visualize_results.py  # 生成图像、频谱对比可视化
│       └── ablation_study.py     # 消融实验脚本
├── scripts/
│   ├── 01_preprocess_data.py     # 运行数据预处理流水线
│   ├── 02_train_stylegan.py      # 启动SES-StyleGAN训练
│   ├── 03_generate_images.py     # 使用训练好的生成器批量生成图像
│   ├── 04_train_diagnostic.py    # 使用扩充数据集训练诊断模型
│   └── 05_evaluate_all.py        # 运行完整评估流程
├── results/
│   ├── generated_images/         # 保存生成的SES图像样本
│   ├── trained_models/           # 保存训练好的生成器、判别器、诊断模型权重
│   ├── logs/                     # 训练日志
│   └── metrics/                  # 评估结果（准确率表格、混淆矩阵等）
├── requirements.txt
└── README.md
```

## Training Workflow
1.  **数据预处理阶段**
    *   **输入**：原始振动信号文件（如CWRU数据集）。
    *   **处理**：运行 `scripts/01_preprocess_data.py`。
    *   **关键操作**：
        *   按 `configs/data_config.yaml` 配置，对信号进行滑动窗口分段（默认长度1024，重叠率50%）[参考P08]。
        *   对每个信号片段，依据[P40]方法计算SES：希尔伯特变换取包络 → FFT → 取幅值平方 → 裁剪有效频率范围。
        *   将一维SES通过插值转换为二维灰度图像（默认224x224），并进行样本内幅值缩放（如min-max到[0,255]）。
        *   划分源域（有标签）和目标域（无标签）数据集。
        *   计算目标域所有SES图像的全局像素均值(μ_t)和标准差(σ_t)，保存为风格原型向量 `s_t` [启发自P28]。
    *   **输出**：`data/processed/` 下的 `.npy` 文件及元数据。

2.  **SES-StyleGAN 训练阶段**
    *   **输入**：源域图像 `I_s`，目标域风格向量 `s_t`，目标域图像 `I_t`。
    *   **处理**：运行 `scripts/02_train_stylegan.py`，调用 `src/training/train_ses_stylegan.py`。
    *   **关键操作**：
        *   **前
