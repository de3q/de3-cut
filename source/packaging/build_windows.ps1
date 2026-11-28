# Build de3 cut for Windows with PyInstaller (onedir).
# Usage: powershell -ExecutionPolicy Bypass -File packaging\build_windows.ps1
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

# Сборка пишет десятки гигабайт во временную папку. Держим их на том же диске,
# где лежит проект: C: на ноутбуках часто забит и сборка падает с ENOSPC.
$BuildTemp = Join-Path $Root ".build-temp"
New-Item -ItemType Directory -Force $BuildTemp | Out-Null
$env:TEMP = $BuildTemp
$env:TMP = $BuildTemp

$SystemPython = "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python312\python.exe"
if (-not (Test-Path $SystemPython)) {
    $cmd = Get-Command python -ErrorAction SilentlyContinue
    if ($cmd) { $SystemPython = $cmd.Source } else { throw "Python 3.12 not found." }
}

$BuildVenv = Join-Path $Root ".build-venv"
$BuildPython = Join-Path $BuildVenv "Scripts\python.exe"
if (-not (Test-Path $BuildPython)) {
    Write-Host "Creating build venv..."
    & $SystemPython -m venv $BuildVenv
}

Write-Host "Installing PyInstaller..."
& $BuildPython -m pip install --disable-pip-version-check --quiet --no-cache-dir "pyinstaller==6.14.2"
if ($LASTEXITCODE -ne 0) { throw "PyInstaller install failed." }

Write-Host "Creating vendor archive..."
New-Item -ItemType Directory -Force (Join-Path $Root "packaging") | Out-Null
$VendorArchive = Join-Path $Root "packaging\vendor.tar.gz"
if (Test-Path $VendorArchive) { Remove-Item $VendorArchive -Force }
& tar.exe -czf $VendorArchive -C (Join-Path $Root "desktop\vendor") .
if ($LASTEXITCODE -ne 0) { throw "tar failed" }

$env:PYTHONPATH = Join-Path $Root "site-packages"
Write-Host "Building de3 cut.exe (this can take several minutes)..."
& $BuildPython -m PyInstaller (Join-Path $Root "packaging\de3_cut.spec") --noconfirm --clean
$Exe = Join-Path $Root "dist\de3 cut\de3 cut.exe"
if (-not (Test-Path $Exe)) { throw "PyInstaller failed (exit $LASTEXITCODE)." }

$Dist = Split-Path -Parent $Exe

Copy-Item (Join-Path $Root "packaging\de3_cut.exe.config") (Join-Path $Dist "de3 cut.exe.config") -Force
Copy-Item (Join-Path $Root "packaging\README-EXE.txt") (Join-Path $Dist "README.txt") -Force
Copy-Item (Join-Path $Root "LICENSE") $Dist -Force

Write-Host ""
Write-Host "Build complete: $Dist\de3 cut.exe" -ForegroundColor Green
Write-Host "User data: %APPDATA%\de3cut"
