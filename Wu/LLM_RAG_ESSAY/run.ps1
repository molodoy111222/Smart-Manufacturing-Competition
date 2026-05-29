$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path

function Get-CondaCommand {
    if ($env:CONDA_EXE -and (Test-Path $env:CONDA_EXE)) {
        return (Resolve-Path $env:CONDA_EXE).Path
    }

    $cmd = Get-Command conda -ErrorAction SilentlyContinue
    if ($cmd -and $cmd.Source -and $cmd.Source -notlike "*WindowsApps*") {
        return $cmd.Source
    }

    throw "Conda not found. Please make sure 'conda' is available in PATH or set CONDA_EXE."
}

$conda = Get-CondaCommand
$env:PYTHONUTF8 = "1"

Push-Location $projectRoot
try {
    & $conda run -n ragessay python -m src
}
finally {
    Pop-Location
}
