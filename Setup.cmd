@echo off
setlocal
pushd "%~dp0"
where py >nul 2>nul
if errorlevel 1 goto usepython
py -3.13 -c "import sys; assert sys.maxsize > 2**32"
if errorlevel 1 goto failed
py -3.13 -m venv .venv
goto install
:usepython
python -c "import sys; assert sys.version_info[:2] == (3,13) and sys.maxsize > 2**32"
if errorlevel 1 goto failed
python -m venv .venv
:install
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -m pip install --no-index --find-links wheelhouse -r requirements-lock.txt
if errorlevel 1 goto failed
echo Offline build environment is ready.
popd
exit /b 0
:failed
echo Build environment requires 64-bit Python 3.13. The installed app does not.
pause
popd
exit /b 1
