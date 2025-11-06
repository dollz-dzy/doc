@echo off

if "%~1"=="" (
    echo [ INFO ] : Introdu un nume pentru fisier
    exit /b
)

if not exist "%~1" (
    echo [ ERROR ] : fisierul "%~1" nu exista.
    echo [ INFO ] : Scrie numele complet cu extensie.
    exit /b
)

echo.
cmd /c type "%~1"
echo.