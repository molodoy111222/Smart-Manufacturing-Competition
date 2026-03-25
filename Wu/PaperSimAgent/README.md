# PaperSimAgent

PaperSimAgent reads a paper text file, extracts the experiment description, asks the LLM to generate a runnable simulation project, then executes the generated project and saves its outputs under `data/generated_projects/`.

## Recommended Start

From the `PaperSimAgent` directory:

```powershell
.\run.ps1
```

The launcher prefers these interpreters in order:

1. `-PythonExe` passed on the command line
2. `PAPER_SIM_AGENT_PYTHON` environment variable
3. `C:\Users\45244\miniconda3\envs\env\python.exe`
4. `C:\Users\45244\miniconda3\python.exe`
5. A non-WindowsApps `python` found in `PATH`

If you want to force a specific interpreter:

```powershell
.\run.ps1 -PythonExe C:\Users\45244\miniconda3\envs\env\python.exe
```

## Manual Start

If you prefer to start it yourself, run the module form from the project root:

```powershell
C:\Users\45244\miniconda3\envs\env\python.exe -m src.main
```

Do not use:

```powershell
python .\src\main.py
```

That form treats `src\main.py` as a plain script and often causes `ModuleNotFoundError: No module named 'src'`.

## Setup

Install the declared dependencies first:

```powershell
C:\Users\45244\miniconda3\envs\env\python.exe -m pip install -r .\requirements.txt
```

Note: the current code may still need extra packages beyond `requirements.txt` in some environments.

## Input And Output

- Input paper text: `data/input_papers/sample_paper.txt`
- Extracted spec: `data/specs/latest_spec.json`
- Generated projects: `data/generated_projects/`
- Each generated project usually writes figures and CSV files into its own `outputs/` folder

## Typical Workflow

1. Put the paper text into `data/input_papers/sample_paper.txt`
2. Run `.\run.ps1`
3. Check the generated project directory under `data/generated_projects/`
4. Open the generated project's `outputs/` directory

## Common Issues

### `python` command does not work in terminal

On this machine, `python` in `PATH` may point to `WindowsApps`, not to a real interpreter. Prefer `.\run.ps1` or an explicit Python path.

### `ModuleNotFoundError: No module named 'src'`

Run `python -m src.main` from the `PaperSimAgent` root instead of `python .\src\main.py`.

### Missing package errors

Install dependencies with:

```powershell
C:\Users\45244\miniconda3\envs\env\python.exe -m pip install -r .\requirements.txt
```

If a package is still missing, add it to `requirements.txt` and reinstall.
