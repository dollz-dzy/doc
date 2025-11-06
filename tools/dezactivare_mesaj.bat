@echo off 

echo Se sterge mesaj custom 

reg delete "HKCU\Software\Microsoft\Command Processor" /v AutoRun /f

echo Sa sters mesajul custom