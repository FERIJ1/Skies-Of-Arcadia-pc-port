@echo off
subst S: "%~dp0." >nul 2>&1
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=S:\tools\clang+llvm-20.1.8-x86_64-pc-windows-msvc\bin;S:\tools\bin;S:\tools\ninja;S:\tools\cmake\cmake-4.5.1-windows-x86_64\bin;%PATH%"
cd /d S:\
rmdir /s /q S:\build\module-eu 2>nul
set MODULE_TABLES_INC=S:\codegen-eu\generated\module_tables.inc
set GAME_ID=GEAP8P
call S:\recomp\tools\module-win.bat S:\codegen-eu\generated S:\build\module-eu > S:\module_eu.log 2>&1
echo MODULE_RC=%ERRORLEVEL% >> S:\module_eu.log
subst S: /D >nul 2>&1
