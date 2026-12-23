@echo off
setlocal
pushd "%~dp0"
if exist ".venv\Scripts\python.exe" goto build
call Setup.cmd
if errorlevel 1 goto failed
:build
".venv\Scripts\python.exe" build_release.py
if errorlevel 1 goto failed
echo Installer: release\OmidFetchSystem-Setup.exe
pause
popd
exit /b 0
:failed
echo Build failed. See build-work\build.log.
pause
popd
exit /b 1
