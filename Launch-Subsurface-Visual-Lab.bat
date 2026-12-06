@echo off
REM ==============================================================
REM  Subsurface Visual Lab - launcher
REM  developed by Matin Shahin - MIT licence
REM ==============================================================
title Subsurface Visual Lab
cd /d "%~dp0"
:menu
cls
echo.
echo   ==========================================================
echo     SUBSURFACE VISUAL LAB    by Matin Shahin
echo     developed by Matin Shahin
echo   ==========================================================
echo.
echo   0. Hub (all simulators)
echo    1. Gas Well Liquid Loading
echo    2. CO2 Plume ^& Trapping
echo    3. Hydrogen Salt-Cavern Storage
echo    4. Geothermal Doublet
echo    5. Waterflood - Buckley-Leverett
echo    6. Nodal Analysis
echo    7. Drilling Mud-Weight Window
echo    8. Uncertainty - Monte Carlo Volumetrics
echo    9. Matrix Acidizing
echo   10. Hydraulic Fracturing
echo   11. Sucker-Rod Pump
echo   12. ESP - Electrical Submersible Pump
echo   13. Gas-Lift Unloading
echo   14. Skin ^& Stimulation Selector
echo   15. How Well Logging Works
echo   16. How Seismic Acquisition Works
echo.
echo   Q. Quit
echo.
set "choice="
set /p choice="  Choose a number (0-16) and press Enter: "
if /i "%choice%"=="Q" goto end
if "%choice%"=="" set "choice=0"
if "%choice%"=="0" start "" "%~dp0index.html" & goto end
if "%choice%"=="1" start "" "%~dp0tools\01-gas-well-liquid-loading\index.html" & goto end
if "%choice%"=="2" start "" "%~dp0tools\02-co2-plume-storage\index.html" & goto end
if "%choice%"=="3" start "" "%~dp0tools\03-hydrogen-salt-cavern\index.html" & goto end
if "%choice%"=="4" start "" "%~dp0tools\04-geothermal-doublet\index.html" & goto end
if "%choice%"=="5" start "" "%~dp0tools\05-waterflood-buckley-leverett\index.html" & goto end
if "%choice%"=="6" start "" "%~dp0tools\06-nodal-analysis\index.html" & goto end
if "%choice%"=="7" start "" "%~dp0tools\07-drilling-mud-window\index.html" & goto end
if "%choice%"=="8" start "" "%~dp0tools\08-monte-carlo-volumetrics\index.html" & goto end
if "%choice%"=="9" start "" "%~dp0tools\09-matrix-acidizing\index.html" & goto end
if "%choice%"=="10" start "" "%~dp0tools\10-hydraulic-fracturing\index.html" & goto end
if "%choice%"=="11" start "" "%~dp0tools\11-sucker-rod-pump\index.html" & goto end
if "%choice%"=="12" start "" "%~dp0tools\12-esp-electrical-submersible-pump\index.html" & goto end
if "%choice%"=="13" start "" "%~dp0tools\13-gas-lift-unloading\index.html" & goto end
if "%choice%"=="14" start "" "%~dp0tools\14-skin-stimulation-selector\index.html" & goto end
if "%choice%"=="15" start "" "%~dp0tools\15-how-well-logging-works\index.html" & goto end
if "%choice%"=="16" start "" "%~dp0tools\16-how-seismic-acquisition-works\index.html" & goto end
echo   Unknown choice.
timeout /t 2 >nul
goto menu
:end
exit /b 0
