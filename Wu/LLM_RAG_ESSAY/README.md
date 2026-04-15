# LLM_RAG_ESSAY

## Run

Use the project root as the working directory. This repo is already compatible with the local Conda environment `ragessay`.

```powershell
cd Wu\LLM_RAG_ESSAY
C:\Users\45244\miniconda3\Scripts\conda.exe run -n ragessay python -m src
```

If you want to activate the environment first:

```powershell
cd Wu\LLM_RAG_ESSAY
C:\Users\45244\miniconda3\Scripts\activate
conda activate ragessay
python -m src
```

If you need to install or refresh dependencies inside that environment:

```powershell
cd Wu\LLM_RAG_ESSAY
C:\Users\45244\miniconda3\Scripts\conda.exe run -n ragessay python -m pip install -r requirements.txt
```

If your environment does not support `python -m src`, this is equivalent:

```powershell
C:\Users\45244\miniconda3\Scripts\conda.exe run -n ragessay python -m src.main
```

Do not run `python src/main.py` directly, because `src/main.py` uses package-relative imports.

## Required configuration

Create or update `.env` in this folder:

```env
SILICONFLOW_API_KEY=your_key_here
```

Optional overrides:

```env
BASE_URL=https://api.siliconflow.cn/v1
MODEL=Pro/deepseek-ai/DeepSeek-V3.2
```

## Runtime notes

- `faiss-cpu` is required for index build and retrieval.
- `torch` and `sentence-transformers` are required for embedding.
- The default config prefers `cuda`, but the code falls back to `cpu` when CUDA is unavailable.
- `data/raw` must contain at least one `.md` or `.txt` file when `configs/config.yaml` uses `skeleton.mode: from_raw`.

## Merge final TeX

After `outputs/latex_sections/body.tex` is generated, merge it into the LaTeX template with:

```powershell
python scripts/merge_body_into_template.py
```
