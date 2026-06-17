@echo off
setlocal
cd /d "%~dp0"

echo Building PdfToImages.exe
echo.

where python >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python was not found.
  echo Install Python 3.10+ on this build machine, then run this BAT again.
  pause
  exit /b 1
)

python -m pip install --upgrade pip
if errorlevel 1 goto fail

python -m pip install -r requirements.txt
if errorlevel 1 goto fail

python -m PyInstaller ^
  --clean ^
  --noconfirm ^
  --onefile ^
  --windowed ^
  --name PdfToImages ^
  pdf_to_images_gui.py
if errorlevel 1 goto fail

echo.
echo Build complete:
echo %CD%\dist\PdfToImages.exe
echo.
echo Send only this EXE to final users.
pause
exit /b 0

:fail
echo.
echo [ERROR] Build failed.
pause
exit /b 1
