@echo off
echo.

if "%~1"=="" (
    set "target=."
) else (
    set "target=%~1"
)

for /d %%d in ("%target%\*") do echo %%~nxd/

for %%f in ("%target%\*") do (
    if not exist "%%f\" echo %%~nxf
)

echo.