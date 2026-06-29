$Repo = Split-Path -Parent $MyInvocation.MyCommand.Path
$Python = Join-Path $Repo ".venv\Scripts\python.exe"
$App = Join-Path $Repo "scripts\terminal_app.py"
if (-not (Test-Path -LiteralPath $Python)) {
    $Python = "python"
}

if (Get-Command wt.exe -ErrorAction SilentlyContinue) {
    Start-Process wt.exe -ArgumentList @(
        "new-window",
        "--title", "PyPI-AI Terminal",
        "cmd", "/k", "`"$Python`" `"$App`""
    )
} else {
    Start-Process powershell.exe -ArgumentList @(
        "-NoExit",
        "-ExecutionPolicy", "Bypass",
        "-Command", "Set-Location -LiteralPath `"$Repo`"; & `"$Python`" `"$App`""
    )
}
