# Only seq01. Prompts stay on the local machine; no credential files are written.
$ErrorActionPreference = 'Stop'
$RepoD27 = Split-Path -Parent $PSScriptRoot
$PyD27 = Join-Path $RepoD27 '.venv\Scripts\python.exe'
$ZipD27 = Join-Path (Split-Path -Parent $RepoD27) 'd27-cvat\seq01.zip'
$PreviousPasswordD27 = $env:CVAT_PASSWORD
$PreviousUserD27 = $env:D27_CVAT_USER
$PreviousUtf8D27 = $env:PYTHONUTF8
$PreviousLocationD27 = Get-Location
try {
    Set-Location -LiteralPath $RepoD27
    $env:PYTHONUTF8 = '1'
    & $PyD27 check_setup.py --data data --cvat-url http://localhost:8080
    if ($LASTEXITCODE -ne 0) { throw 'Environment check failed; no import attempted.' }
    if (-not (Test-Path -LiteralPath $ZipD27 -PathType Leaf)) { throw 'Missing seq01 ZIP.' }
    $PackageD27 = Import-Csv -LiteralPath (Join-Path $PSScriptRoot 'cvat_packages.csv') |
        Where-Object { $_.seq -eq 'sequence_01' }
    if (@($PackageD27).Count -ne 1) { throw 'Missing or ambiguous seq01 package receipt.' }
    if ((Get-FileHash -LiteralPath $ZipD27 -Algorithm SHA256).Hash -ne $PackageD27.sha256) {
        throw 'ZIP hash differs from verified package; no import attempted.'
    }
    Write-Host 'Day27 seq01 only. Enter your own LOCAL CVAT credentials. Do not send them in chat.'
    $env:D27_CVAT_USER = Read-Host 'CVAT username'
    if ([string]::IsNullOrWhiteSpace($env:D27_CVAT_USER)) { throw 'Username is required.' }
    $SecureD27 = Read-Host 'CVAT password (hidden)' -AsSecureString
    $env:CVAT_PASSWORD = [System.Net.NetworkCredential]::new('', $SecureD27).Password
    & $PyD27 scripts/push_cvat_labels.py create --seq data/sequence_01 --zip $ZipD27 --group NHOM47 --host http://localhost:8080 --user $env:D27_CVAT_USER
    if ($LASTEXITCODE -ne 0) { throw 'Original import script failed. Inspect the local console before retrying.' }
    & $PyD27 ket-qua/verify_seq01_import.py
    if ($LASTEXITCODE -ne 0) { throw 'Read-only metadata verification failed; do not record T1 as complete.' }
    Write-Host 'Import verified. STOP: open frame 0, compare cam01/cam03/cam05 yourself, then fill T1 in TEAM.md.'
    Write-Host 'Technical receipt: local/cvat_seq01_import.json. No flags, holdout, tags or Git operations were run.'
}
catch {
    Write-Host ('STOP: ' + $_.Exception.Message) -ForegroundColor Red
}
finally {
    $env:CVAT_PASSWORD = $PreviousPasswordD27
    $env:D27_CVAT_USER = $PreviousUserD27
    $env:PYTHONUTF8 = $PreviousUtf8D27
    $SecureD27 = $null
    Set-Location -LiteralPath $PreviousLocationD27.Path
}
