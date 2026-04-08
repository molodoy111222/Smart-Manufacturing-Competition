param(
    [string]$PythonExe = "",
    [string]$Paper = ""
)

$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path

function Get-UsablePythonFromCommand {
    param(
        [string]$CommandName
    )

    $cmd = Get-Command $CommandName -ErrorAction SilentlyContinue
    if (-not $cmd) {
        return $null
    }

    if ($cmd.Source -like "*WindowsApps*") {
        return $null
    }

    return $cmd.Source
}

function Resolve-PythonExe {
    param(
        [string]$RequestedPython
    )

    $candidates = @()

    if ($RequestedPython) {
        $candidates += $RequestedPython
    }

    if ($env:PAPER_SIM_AGENT_PYTHON) {
        $candidates += $env:PAPER_SIM_AGENT_PYTHON
    }

    $candidates += @(
        "C:\Users\45244\miniconda3\envs\env\python.exe",
        "C:\Users\45244\miniconda3\python.exe"
    )

    $pythonFromPath = Get-UsablePythonFromCommand -CommandName "python"
    if ($pythonFromPath) {
        $candidates += $pythonFromPath
    }

    foreach ($candidate in $candidates) {
        if ($candidate -and (Test-Path $candidate)) {
            return (Resolve-Path $candidate).Path
        }
    }

    throw "No usable Python interpreter found. Use -PythonExe <path> or set PAPER_SIM_AGENT_PYTHON."
}

$pythonPath = Resolve-PythonExe -RequestedPython $PythonExe

Write-Host "Using Python:" $pythonPath
Push-Location $projectRoot
try {
    if ($Paper) {
        & $pythonPath -m src.main --paper $Paper
    }
    else {
        & $pythonPath -m src.main
    }
}
finally {
    Pop-Location
}
