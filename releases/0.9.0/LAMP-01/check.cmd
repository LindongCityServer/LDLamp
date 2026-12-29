@echo off
setlocal
chcp 65001 >nul
python -I -B -X utf8 "%~dp0check.py" %*
set "rc=%errorlevel%"
if not defined LAMP_NO_PAUSE pause
exit /b %rc%