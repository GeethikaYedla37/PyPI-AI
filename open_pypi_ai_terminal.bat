@echo off
cd /d "%~dp0"
set "PYPI_AI_PYTHON=%~dp0.venv\Scripts\python.exe"
if not exist "%PYPI_AI_PYTHON%" set "PYPI_AI_PYTHON=python"
start "PyPI-AI Terminal" cmd /k ""%PYPI_AI_PYTHON%" "%~dp0scripts\terminal_app.py""
