# Smart-Manufacturing-Competition

## 1. Git 常用操作

### 1.1 上传操作

```bash
git status
git add .
git commit -m "remove python files and add team folders"
git push origin main
```

### 1.2 每次开发前拉取仓库

```bash
git pull --rebase origin main
```

---

## 2. Conda 环境配置

### 2.1 第一次使用

```bash
conda env create -f environment.yml
```

### 2.2 后续使用其他人更新好的 `environment.yml`

```bash
conda env update -f environment.yml --prune
```

### 2.3 激活环境

```bash
conda activate env
```

---

## 3. GitHub 连接与代理设置

如果终端不能连接到 GitHub，可以以管理员模式启动 `cmd`，并尝试设置代理。

> 注意：下面的 `7890` 或 `7897` 需要替换为自己的代理端口。

### 3.1 临时设置当前终端代理

```bat
set https_proxy=http://127.0.0.1:7890
set http_proxy=http://127.0.0.1:7890
curl -I https://github.com
```

### 3.2 设置 Git 全局代理

```bat
git config --global http.proxy  http://127.0.0.1:7897
git config --global https.proxy http://127.0.0.1:7897
```

---

## 4. 批量清理原始知识库

### 4.1 清理迁移过去的原始知识库

```bash
cd /Users/joe/Downloads/codex/Smart-Manufacturing-Competition/Yu/Analysis && \
for d in data/chunks data/cleaned data/example data/raw; do
    find "$d" -mindepth 1 -exec rm -rf {} +
done
```

### 4.2 清理 PDF 和 MinerU 输出内容

```bash
find "/Users/joe/Downloads/codex/Smart-Manufacturing-Competition/Yu/DownloadPDF/Paper_test/mineru_out" -mindepth 1 -exec rm -rf {} + && \
find "/Users/joe/Downloads/codex/Smart-Manufacturing-Competition/Yu/DownloadPDF/Paper_test/pdfs" -mindepth 1 -exec rm -rf {} +
```

---

## 5. 执行脚本顺序

```bash
cd /Users/joe/Downloads/codex/Smart-Manufacturing-Competition/Yu/DownloadPDF && \
source /opt/anaconda3/etc/profile.d/conda.sh && \
conda activate env && \
python ieee_pipeline.py && \
python mineru_convert.py && \
cd ../Analysis && \
python -m src.main && \
python -m src.polish_standard_paper
```

---

## 6. Codex 快速切换 ChatGPT / API Provider

配置文件路径：

```bat
notepad "%USERPROFILE%\.codex\config.toml"
```

### 6.1 方案一：官方 ChatGPT / OpenAI

```toml
model_provider = "openai"
model = "gpt-5.5"
disable_response_storage = true
model_reasoning_effort = "medium"

[windows]
sandbox = "elevated"

[projects.'D:\Smart Manufacturing Competition']
trust_level = "trusted"

[projects.'d:\']
trust_level = "trusted"

[tui.model_availability_nux]
"gpt-5.5" = 1
```

### 6.2 方案二：packycode API Provider

```toml
model_provider = "packycode"
model = "gpt-5.5"
disable_response_storage = true
model_reasoning_effort = "medium"

[windows]
sandbox = "elevated"

[model_providers.packycode]
name = "packycode"
base_url = "https://codex-api.packycode.com/v1"
wire_api = "responses"
requires_openai_auth = true

[projects.'D:\Smart Manufacturing Competition']
trust_level = "trusted"

[projects.'d:\']
trust_level = "trusted"

[tui.model_availability_nux]
"gpt-5.5" = 1
```

```toml
model = "mimo-v2.5-pro"
model_provider = "mimo"

[model_providers.mimo]
name = "mimo"
env_key = "MIMO_API_KEY"
base_url = "BASE_URL"
wire_api = "responses"
```

### 6.3 修改后刷新 VS Code

在 VS Code 中执行：

```text
Ctrl + Shift + P
Developer: Reload Window
```