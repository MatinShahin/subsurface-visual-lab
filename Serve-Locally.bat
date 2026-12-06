@echo off
REM Optional: serve the lab on http://localhost:8000 (needs Python 3 installed)
title Subsurface Visual Lab - local server
cd /d "%~dp0"
where py >nul 2>nul && (set PY=py) || (set PY=python)
start "" http://localhost:8000/
echo Serving Subsurface Visual Lab at http://localhost:8000  (close this window to stop)
%PY% -m http.server 8000
