# PaperSimAgent

PaperSimAgent 用于读取论文文件，抽取其中的实验描述，调用大模型自动生成可运行的仿真项目，并执行生成项目，将结果保存到 `data/generated_projects/` 下。

## 推荐运行方式

在 `PaperSimAgent` 目录下运行：

```powershell
.\run.ps1
```

如果要指定 `data/input_papers/` 目录中的某个 TXT 或 PDF 文件：

```powershell
.\run.ps1 -Paper .\data\input_papers\your_paper.pdf
```

如果要直接运行任意绝对路径下的论文文件：

```powershell
.\run.ps1 -Paper "C:\Users\45244\OneDrive\桌面\final_essay_full.pdf"
```

启动脚本会按以下顺序选择 Python 解释器：

1. 命令行传入的 `-PythonExe`
2. 环境变量 `PAPER_SIM_AGENT_PYTHON`
3. `C:\Users\45244\miniconda3\envs\env\python.exe`
4. `C:\Users\45244\miniconda3\python.exe`
5. `PATH` 中可用且不属于 `WindowsApps` 的 `python`

如果你想强制指定解释器：

```powershell
.\run.ps1 -PythonExe C:\Users\45244\miniconda3\envs\env\python.exe
```

## 手动运行方式

如果你想不用 `run.ps1`，也可以在项目根目录下直接运行模块入口：

```powershell
C:\Users\45244\miniconda3\envs\env\python.exe -m src.main
```

指定某个论文文件：

```powershell
C:\Users\45244\miniconda3\envs\env\python.exe -m src.main --paper .\data\input_papers\your_paper.pdf
```

也可以直接传绝对路径：

```powershell
C:\Users\45244\miniconda3\envs\env\python.exe -m src.main --paper "C:\Users\45244\OneDrive\桌面\final_essay_full.pdf"
```

不要使用下面这种方式：

```powershell
python .\src\main.py
```

这种写法会把 `src\main.py` 当成普通脚本运行，容易触发 `ModuleNotFoundError: No module named 'src'`。

## 环境准备

先安装依赖：

```powershell
C:\Users\45244\miniconda3\envs\env\python.exe -m pip install -r .\requirements.txt
```

## 输入与输出

- 输入论文文件：`data/input_papers/` 下的 `.txt` 或 `.pdf`
- 抽取后的实验规格：`data/specs/latest_spec.json`
- 生成项目目录：`data/generated_projects/`
- 每个生成项目通常会在自己的 `outputs/` 目录下输出 CSV 和图表

## 典型使用流程

1. 将论文文件放入 `data/input_papers/`，格式可以是 `.txt` 或 `.pdf`
2. 运行 `.\run.ps1`，或使用 `-Paper` 指定具体文件
3. 查看 `data/generated_projects/` 中新生成的项目目录
4. 打开生成项目中的 `outputs/` 目录查看结果

## 常用命令

安装依赖：

```powershell
C:\Users\45244\miniconda3\envs\env\python.exe -m pip install -r .\requirements.txt
```

运行默认样例论文：

```powershell
.\run.ps1
```

运行项目目录中的 PDF：

```powershell
.\run.ps1 -Paper .\data\input_papers\sample_paper.pdf
```

运行外部 PDF：

```powershell
.\run.ps1 -Paper "C:\Users\45244\OneDrive\桌面\final_essay_full.pdf"
```

## 生成项目示例

PaperSimAgent 运行完成后，会在 `data/generated_projects/` 下生成一个可以单独运行的仿真项目。

例如：

- `data/generated_projects/multi_usv_formation_sim/`

生成项目中常见的文件包括：

- `main.py`：生成项目的运行入口
- `config_quick.yaml`：快速验证配置
- `config_full.yaml`：较完整实验配置
- `visualization.py` 或 `plot_utils.py`：绘图模块
- `outputs/`：结果目录

你也可以单独运行某个已生成项目：

```powershell
cd .\data\generated_projects\multi_usv_formation_sim
C:\Users\45244\miniconda3\envs\env\python.exe .\main.py
```

运行 full 配置：

```powershell
cd .\data\generated_projects\multi_usv_formation_sim
C:\Users\45244\miniconda3\envs\env\python.exe .\main.py --config .\config_full.yaml
```

生成项目中常见的输出文件包括：

- `results_summary.csv`：按算法或参数汇总后的结果
- `results_detail.csv`：逐步数据或逐次实验数据
- `tracking_error_over_time.png` 或 `metric_over_time.png`：时间序列指标图
- `final_performance_comparison.png`：最终性能对比图
- `control_inputs.png`：控制输入或控制能量图
- `convergence_time_distribution.png` 或 `metric_distribution.png`：多次重复实验下的分布图

需要注意的是，生成项目通常是“近似实现”：

- 目标是保证可运行、可验证
- 不保证严格复现论文中的每个数学细节或理论证明

## 常见问题

### 终端里的 `python` 命令不可用

这台机器上的 `python` 可能指向 `WindowsApps` 的占位入口，而不是真实解释器。优先使用 `.\run.ps1` 或显式指定 Python 路径。

### 报错 `ModuleNotFoundError: No module named 'src'`

请在 `PaperSimAgent` 根目录下使用：

```powershell
python -m src.main
```

不要直接运行：

```powershell
python .\src\main.py
```

### 缺少依赖包

请先执行：

```powershell
C:\Users\45244\miniconda3\envs\env\python.exe -m pip install -r .\requirements.txt
```

如果仍然缺包，再补充到 `requirements.txt` 后重新安装。

### PDF 可以打开，但提取不到正文

当前 PDF 读取支持的是“文本型 PDF”。如果你的 PDF 是扫描版、图片版或 OCR 不完整，可能无法直接提取文字。这种情况下建议：

1. 先做 OCR
2. 或者先转成 `.txt` 再输入程序
