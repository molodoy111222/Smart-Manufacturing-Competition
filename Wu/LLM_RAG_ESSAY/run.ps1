$conda = "C:\Users\45244\miniconda3\Scripts\conda.exe"

if (-not (Test-Path $conda)) {
    throw "Conda not found: $conda"
}

$env:PYTHONUTF8 = "1"
& $conda run -n ragessay python -m src
