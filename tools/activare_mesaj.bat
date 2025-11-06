@echo off

echo Se adauga mesaj custom...

reg add "HKCU\Software\Microsoft\Command Processor" /v AutoRun /d "if exist \"%CD%\\.autorun.cmd\" call \"%CD%\\.autorun.cmd\"" /f

echo Sa adaugat!