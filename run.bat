@echo off
cd /d "%~dp0"

set "PYTHON=python"

if exist ".venv\Scripts\python.exe" (
    set "PYTHON=.venv\Scripts\python.exe"
)

"%PYTHON%" -X utf8 src\run_workflow.py
exit /b %errorlevel%
