@echo off
cd /d %~dp0

if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

pyinstaller ^
  --noconfirm ^
  --clean ^
  --onedir ^
  --windowed ^
  --name "ProjectKeeper" ^
  main.py

echo.
echo Build complete.
echo Portable folder: dist\ProjectKeeper\
pause
