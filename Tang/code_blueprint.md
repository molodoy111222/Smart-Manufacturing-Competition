# Code Blueprint

## Project

- project_name: rl_in_roboarm_research
- method_scope: 面向 2-DOF 平面机械臂扰动轨迹跟踪的有界增益自适应 PID-TD3 混合控制最小可行原型。
- source_of_truth: `07_code/live_code_dialogue.md` 中 code 阶段已保留/采纳的设计收敛记录。

## Module Graph

### Module Responsibilities

- `PIDTD3TwoDOFEnv` 负责封装机械臂动力学、PID 基线控制、扰动注入、奖励计算和终止逻辑，是训练与评估共享的唯一环境契约。
- `TD3Trainer` 仅负责稳定训练闭环；完整评估、基线调度和消融实验留给独立脚本处理，避免训练器职责膨胀。

### Interfaces And Data Contracts

- 状态按 `q, dq, e, integral_e, e_history` 组织，首版固定 `k=4`。
- 智能体仅输出 6 维归一化 `delta_gains`，动作到物理增益的映射、缩放与正值约束全部留在环境端。
- 首版默认 `control_dt=0.02s`、`sim_dt=0.002s`，每个控制周期执行 10 个仿真子步。
- 积分防饱和采用 `i_max = 0.5 * q_max` 的首版设置，并按关节分别裁剪积分项。
- 奖励保持“误差主导、能耗与约束为辅、平滑最弱”的层次，首版允许 `alpha_c` 为较小正值而非直接置零。
- `env.step(action)` 必须返回 `(next_state, reward, terminated, truncated, info)`；其中 `info` 至少包含 `ref_q`、`actual_q`、`tau`、`constraint_violation`、`delta_gains`，以支撑轻量训练评估与完整离线评估。
- `MetricsEvaluator.update()` 接收完整逐步元组 `(state, action, reward, next_state, terminated, truncated, info)`；`finalize_episode()` 输出单回合指标字典，`get_summary()` 输出跨回合汇总统计。
- `train.py`、`evaluate.py`、`run_baselines.py`、`run_ablation_study.py` 都通过统一配置加载器读取 `env.yaml`、`train.yaml`、`eval.yaml`，保证实验复现路径一致。

### Risks And Deferred Decisions

- 训练稳定性：TD3对超参数（特别是学习率、探索噪声、目标更新率）较为敏感。缓解：在 `train.yaml` 中提供经过文献[P18]验证的默认值，并在 `README.md` 中说明调参建议。
- 评估开销：频繁评估（`eval_freq` 较小）会增加训练时间。权衡：默认设置 `eval_freq=10_000` 以平衡监控开销与模型保存机会。
- 经验缓冲区大小：过小的缓冲区可能导致样本相关性过强，过大会占用大量内存。默认：设置为 `1e6`，是常见选择[P18]。
- 纯 TD3 力矩输出基线可能明显更不稳定，需要允许其使用更保守的探索与学习率设置，并在结果表中标记训练稳定性。
- 残差力矩动作、SAC、sim-to-real、多任务适配器等扩展明确后置，不写入首版主干模块图。

## Prototype File Tree

### Prototype Tree

```text
rl_in_roboarm_research/
├── configs/
│   ├── env.yaml
│   ├── train.yaml
│   └── eval.yaml
├── scripts/
│   ├── train.py
│   ├── evaluate.py
│   ├── run_baselines.py
│   └── run_ablation_study.py
├── src/
│   ├── envs/
│   │   ├── __init__.py
│   │   ├── pid_td3_2dof_env.py
│   │   └── utils/
│   │       ├── dynamics.py
│   │       ├── pid_controller.py
│   │       ├── trajectory_generator.py
│   │       └── disturbance_injector.py
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── td3.py
│   │   ├── buffer.py
│   │   └── networks.py
│   ├── training/
│   │   ├── __init__.py
│   │   └── trainer.py
│   └── utils/
│       ├── __init__.py
│       ├── metrics_evaluator.py
│       ├── logging.py
│       └── helpers.py
├── data/
│   └── trajectories/
├── outputs/
│   └── experiments/
│       └── <timestamp>_<exp_name>/
│           ├── logs/
│           ├── checkpoints/
│           └── eval_results/
└── tests/
    ├── test_env.py
    ├── test_agent.py
    └── test_metrics.py
```

### File Responsibilities

- `configs/env.yaml` 聚合机械臂动力学、PID 初值、参考轨迹、扰动类型、关节/速度/力矩约束，以及 `k`、`control_dt`、`sim_dt`、`i_max` 等环境核心参数。
- `configs/train.yaml` 聚合训练器、智能体和缓冲区参数，至少包括 `start_steps`、`update_after`、`update_every`、`gradient_steps`、`batch_size`、`actor_lr`、`critic_lr`、`eval_freq`、`save_freq`。
- `configs/eval.yaml` 聚合评估回合数、随机种子、`steady_state_error_band`、`steady_state_window`、可选末端指标开关以及输出格式控制。
- `scripts/run_baselines.py` 负责组织固定 PID、纯 TD3 力矩输出、PID+TD3 增益调节三条主基线；`scripts/run_ablation_study.py` 按优先级组织历史状态、平滑惩罚和约束权重相关消融。

### Config And Artifact Anchors

- 训练输出统一落到 `outputs/experiments/<timestamp>_<exp_name>/`，其中 `checkpoints/` 明确保留 `best`、`latest`、`final` 三类模型。
- `eval_results/` 默认写入 `eval_results.json`，并可选导出 CSV 与图表，供基线和消融脚本复用。
- 首版坚持三主配置文件，不再拆成过多细碎 YAML；如需为纯 TD3 基线提供更保守配置，应通过局部覆盖方式实现，而不是再平铺新的主配置层级。

## Training Workflow

### Training Stages

- 初始化阶段：`train.py` 加载 `env.yaml`、`train.yaml`、`eval.yaml`，分别独立构造训练环境与评估环境；二者不能共享同一个 `dynamics` 或 `pid` 实例，以避免隐藏状态串扰。
- 环境阶段：训练环境使用保守的 6 维增益调节动作空间，环境内部负责归一化动作到物理增益的映射、正值约束、anti-windup、奖励计算与异常终止保护。
- 交互阶段：当 `t < start_steps` 时使用随机动作填充缓冲区；之后切换为带高斯噪声的 TD3 策略动作。默认将 `update_after` 设为 `start_steps`，以便训练逻辑更直观；如需更早学习，可在配置中单独覆盖。
- 更新阶段：仅当 `t >= update_after`、`len(buffer) >= batch_size` 且 `t % update_every == 0` 时触发梯度更新；每次更新循环执行 `gradient_steps` 次 `agent.update(batch)`，避免把 `gradient_steps` 再重复传入 `update()` 接口。
- 轻量评估阶段：训练器内部只做 `avg_return`、`avg_episode_len`、`avg_rmse` 三项监控；超调量、稳态误差、能耗和约束统计全部留给独立 `evaluate.py` 与 `MetricsEvaluator`。
- 收尾阶段：训练结束保存 `final` 模型，并将 `best` 模型作为默认评估入口；如出现严重越界、NaN/Inf 或连续若干步力矩接近饱和，应显式记录原因。

### Runtime Entry Points

- `python scripts/train.py --env-config configs/env.yaml --train-config configs/train.yaml --experiment-name <exp_name>`：启动训练主流程，创建 `env`、`eval_env`、`TD3Agent`、`ReplayBuffer`、`TD3Trainer` 与日志目录。
- `python scripts/evaluate.py --env-config configs/env.yaml --eval-config configs/eval.yaml --checkpoint <best_or_final>`：在独立评估环境中运行无噪声策略，并输出 `eval_results.json` 与可选 CSV/图表。
- `python scripts/run_baselines.py ...`：依次运行固定 PID、纯 TD3 力矩输出、PID+TD3 增益调节三条主基线，并复用统一评估入口。
- `python scripts/run_ablation_study.py ...`：按“有无历史状态”优先，其次“有无平滑惩罚”，再次“增强约束惩罚”的顺序运行消融，残差力矩相关动作消融后置。

### Logging Checkpoints And Failure Gates

- 训练日志优先保留 TensorBoard 与本地结构化日志，不引入 WandB。
- 训练器在回合结束时记录 `episode_return`、`episode_length`，并在轻量评估时记录 `avg_return`、`avg_episode_len`、`avg_rmse`；日志器必须允许为空值，以便无日志器模式下仍可运行。
- 检查点策略：每次评估后仅在 `avg_return` 改善时覆盖 `best`；按固定频率覆盖 `latest`；训练结束保存 `final`。
- 经验回放存储的终止标志统一为 `done = terminated or truncated`，避免时间截断回合信息丢失。
- 更新前必须显式检查 `len(buffer) >= batch_size`；若网络输出、损失或关键张量出现 NaN/Inf，应立即记录上下文并中止当前训练轮次。
- 连续若干步力矩达到上限附近时应作为独立异常终止类型单独计数，以区分普通越界、最大步数终止和数值失稳。

## Evaluation Script Checklist

### Evaluation Scripts

- `scripts/evaluate.py`：评估主入口，负责加载 `env.yaml`、`eval.yaml` 与指定检查点，实例化独立 `PIDTD3TwoDOFEnv`，并运行无噪声策略。
- `src/utils/metrics_evaluator.py`：统一指标计算模块，负责逐步累计、单回合收口与跨回合汇总，并支持 `N/A` 指标处理。
- `scripts/run_baselines.py`：复用统一评估入口比较固定 PID、纯 TD3 力矩输出和 PID+TD3 增益调节三条主基线。
- `scripts/run_ablation_study.py`：围绕主方法复用统一评估流程，运行关键消融并输出与主实验同口径的结果文件。

### Metrics And Tables

- 跟踪性能：按关节优先报告 RMSE、MAE、最大超调量、调整时间和稳态误差；其中超调量、调整时间和稳态误差必须由 `steady_state_error_band` 与 `steady_state_window` 参数化。
- 控制代价与平滑性：报告控制能耗（力矩平方积分）与动作变化率；动作平滑性既服务奖励分析，也服务消融对比。
- 安全约束：报告关节位置、速度、力矩约束违反次数与违反时间占比，并与特殊终止次数联动分析。
- 增益调节行为：对 PID+TD3 方法报告 `delta_gains` 的标准差、平均绝对值和必要的范围统计；固定 PID 等不适用项返回 `N/A`。
- 回合统计与输出：`MetricsEvaluator.finalize_episode()` 输出单回合指标字典，`get_summary()` 输出跨回合均值/标准差；默认写入 `eval_results.json`，并可选导出 CSV 与图表。

### Ablations And Baselines

- 主基线固定为：固定 PID、纯 TD3 力矩输出、PID+TD3 增益调节（我们的方法）；其中纯 TD3 基线允许使用更保守的超参数并在结果表中注明稳定性状态。
- 消融优先级固定为：1) 有无历史状态；2) 有无平滑惩罚；3) 更强约束惩罚；残差力矩动作空间相关消融后置，不纳入首版核心清单。
- 评估脚本必须在运行前显式检查 `info` 字段完整性；若缺少 `ref_q`、`actual_q`、`tau`、`constraint_violation`、`delta_gains` 等关键字段，应告警或报错，而不是静默降级。

## Open Questions

- 纯 TD3 力矩输出基线若持续不稳定，是否仅通过更保守超参数缓解，还是需要更换为更稳的端到端 DRL 参照方法。
- 首版是否只报告关节空间指标，还是在资源允许时同步补充末端空间指标作为附录或可选输出。
- 在不破坏最小可行主线的前提下，后续何时再考虑残差力矩补偿、SAC 对照或 sim-to-real 扩展。
