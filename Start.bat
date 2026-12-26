@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
if not exist .venv\Scripts\python.exe (
  py -3 -m venv .venv || python -m venv .venv || goto fail
)
set "PY=.venv\Scripts\python.exe"
echo 1. Serial GUI    2. Factory flash [overwrites settings]
choice /c 12 /n
if errorlevel 2 goto flash
"%PY%" -m pip install pyserial==3.5 || goto fail
"%PY%" gui\watch.py
goto end
:flash
"%PY%" -m pip install -r requirements.txt || goto fail
"%PY%" flash.py
goto end
:fail
echo Setup failed. Check Python and Internet connection.
:end
pause
