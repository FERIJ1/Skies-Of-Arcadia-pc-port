@echo off
subst S: "%~dp0." >nul 2>&1
cd /d S:\
S:\recomp\build\dolrecomp\dolrecomp.exe --cpu broadway S:\newrus_full_main.dol GEAP8P S:\out_gen > S:\codegen.log 2>&1
echo RC=%ERRORLEVEL% >> S:\codegen.log
subst S: /D >nul 2>&1
