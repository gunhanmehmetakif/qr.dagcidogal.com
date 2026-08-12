@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo.
echo   Dagci Dogal - yerel onizleme
echo   ---------------------------------------------
echo   Kartvizit : http://localhost:8099/dagcidogal
echo   Ana sayfa : http://localhost:8099/
echo.
echo   Durdurmak icin bu pencerede Ctrl+C
echo.

start "" "http://localhost:8099/dagcidogal"
python -m http.server 8099
