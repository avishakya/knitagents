@echo off
where py >nul 2>nul
if errorlevel 1 goto python_fallback
py -3 "%~dp0scripts\generate_agent_files.py" %*
exit /b %errorlevel%
:python_fallback
python "%~dp0scripts\generate_agent_files.py" %*
exit /b %errorlevel%
