@echo off
pushd "%~dp0"
if exist "release\portable\OmidFetchSystem\OmidFetchSystem.exe" (
  start "" "release\portable\OmidFetchSystem\OmidFetchSystem.exe" --dashboard
  popd
  exit /b 0
)
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" main.py --dashboard
) else (
  python main.py --dashboard
)
if errorlevel 1 pause
popd
