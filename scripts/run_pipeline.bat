@echo off
REM ============================================================
REM Nova Retail ETL runner for Windows Task Scheduler
REM Point Task Scheduler at this file to automate daily runs.
REM ============================================================

REM Move to the project root (folder above this script)
cd /d "%~dp0\.."

REM Activate the virtual environment (adjust path if different)
call venv\Scripts\activate.bat

REM Run the pipeline as a module so 'from python.x' imports work,
REM and append output to a dated log file
python -m python.pipeline >> logs\pipeline_%date:~-4%-%date:~3,2%-%date:~0,2%.log 2>&1
