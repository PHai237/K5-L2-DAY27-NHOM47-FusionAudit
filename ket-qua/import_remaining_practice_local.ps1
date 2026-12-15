# Visible local login for practice03/04 only. No Docker/WSL/system commands or Git writes.
$ErrorActionPreference = 'Stop'
$RepoD27 = Split-Path -Parent $PSScriptRoot
$PyD27 = Join-Path $RepoD27 '.venv\Scripts\python.exe'
$PreviousLocationD27 = Get-Location
$PreviousUtf8D27 = $env:PYTHONUTF8
try {
    Set-Location -LiteralPath $RepoD27
    $env:PYTHONUTF8 = '1'
    & $PyD27 -X utf8 ket-qua/import_remaining_practice.py
    if ($LASTEXITCODE -ne 0) { throw 'Import/verification stopped. Preserve partial tasks; do not blindly retry.' }
}
catch {
    Write-Host ('STOP: ' + $_.Exception.Message) -ForegroundColor Red
}
finally {
    $env:PYTHONUTF8 = $PreviousUtf8D27
    Set-Location -LiteralPath $PreviousLocationD27.Path
}
