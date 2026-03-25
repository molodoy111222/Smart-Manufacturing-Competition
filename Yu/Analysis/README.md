# 📚 学术文献综述生成系统 - 使用指南

## 快速开始

### 1. 安装依赖

```bash
cd /Users/joe/Downloads/codex/Smart-Manufacturing-Competition/Yu/Analysis
pip install -r requirements.txt
```

### 2. 配置 API Key

`.env` 文件已配置好：

```bash
# Qwen Embedding API Key（用于文本向量）
QWEN_API_KEY=sk-9123d12fae034c1c8136ea38ef70ec27

# MiniMax LLM API Key（用于生成报告正文）
MINIMAX_API_KEY=sk-cp-q3W-8i5FF_9pw5QbHlZZSwda40e1dsC5upp020Kx-...
```

### 3. 运行（一键完成）

```bash
python -m src.main
```

系统会自动：
1. 📥 从 `DownloadPDF/Paper_test/mineru_out/` 复制论文到 `data/raw`
2. 📦 构建向量索引
3. ✍️ 生成 Markdown 格式文献综述

---

## 📋 断点续传

**支持中断后继续！** 不会重复生成已完成的内容。

- 每完成一个章节会自动保存
- 使用安全写入（先写临时文件再重命名），防止文件损坏
- 中断后会显示"已完成 X 个章节"，下次自动跳过

---

## 📁 目录结构

```
Yu/
├── Analysis/                 # 分析项目
│   ├── src/
│   │   └── main.py         # 主入口
│   ├── data/
│   │   └── raw/            # 论文存放目录（自动生成）
│   └── outputs/            # 生成结果
│       ├── skeleton_sections/   # 章节骨架
│       └── markdown_sections/   # 最终正文 (Markdown)
└── DownloadPDF/
    └── Paper_test/
        └── mineru_out/     # 原始论文来源
```

---

## 📁 输出文件

```
outputs/
├── skeleton_sections/    # 章节骨架
│   ├── outline.txt      # 大纲
│   ├── sections/        # 各章节骨架
│   └── summaries/       # 章节摘要
└── markdown_sections/   # 最终正文 (Markdown)
    ├── sections/        # 各章节正文
    ├── summaries/       # 章节摘要
    └── body.md         # 合并的完整正文 ← 主要输出
```

---

## ⚙️ 配置说明

编辑 `configs/config.yaml`：

```yaml
# 文本分块配置
chunking:
  max_chars: 2200        # 单块最大字符数
  overlap_chars: 300    # 块之间重叠字符数

# 检索配置
retrieval:
  top_k: 10             # 证据检索数量
  style_top_k: 4        # 风格参考检索数量

# LLM 配置（MiniMax）
llm:
  base_url: "https://api.minimaxi.com/v1"
  model: "MiniMax-M2.5-highspeed"
  temperature: 0.3

# Embedding 配置（Qwen）
embedding:
  model: "text-embedding-v4"
  dimensions: 1024
  batch_size: 10
```

---

## 🔧 单独运行

```bash
# 只构建索引（已有索引可跳过）
python -c "from src.main import build_index_pipeline; build_index_pipeline()"

# 只生成报告
python -c "from src.main import generate_report_pipeline; generate_report_pipeline()"
```

---

## ❓ 常见问题

**Q: 中断了怎么办？**
A: 直接重新运行，会自动从断点继续，不会重复生成。

**Q: 索引构建很慢？**
A: 首次运行需要处理所有文档。Qwen API 有速率限制，已设置批处理优化。

**Q: 生成内容不满意？**
A: 可调整 `temperature`（生成随机性）和 `top_k`（检索数量）。

**Q: 如何重新生成？**
A: 删除 `outputs/` 目录下的内容，然后重新运行。

---

## 📝 API 说明

| 功能 | API | 模型 |
|------|-----|------|
| 文本向量 | Qwen | text-embedding-v4 |
| 生成正文 | MiniMax | MiniMax-M2.5-highspeed |

## 📝 输出格式

| 格式 | 说明 |
|------|------|
| 章节标题 | Markdown `##` 二级标题 |
| 子章节 | `###` 三级标题 |
| 公式 | `$...$` 行内公式，`$$...$$` 行间公式 |
| 列表 | `- ` 无序列表，`1. ` 有序列表 |
| 代码 | 反引号 `` `code` `` |
