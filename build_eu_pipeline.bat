@echo off
subst S: "%~dp0." >nul 2>&1
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=S:\tools\bin;S:\tools\ninja;S:\tools\cmake\cmake-4.5.1-windows-x86_64\bin;%PATH%"
cd /d S:\
S:\recomp\build\dolrecomp\dolrecomp.exe -j8 --backend=llvm --state-in-memory S:\main-eu-patched.dol GEAP8P S:\codegen-eu > S:\eu_pipeline.log 2>&1
echo CODEGEN_RC=%ERRORLEVEL% >> S:\eu_pipeline.log
"C:\Users\FERIJ\AppData\Roaming\uv\python\cpython-3.13-windows-x86_64-none\python.exe" -I S:\recomp\lib\ModernGekko\vendor\dolphin\module-template\gen_module_tables.py S:\codegen-eu\generated\generated.h S:\codegen-eu\generated\generated_smc.txt S:\main-eu-patched.dol S:\codegen-eu\generated\module_tables.inc >> S:\eu_pipeline.log 2>&1
echo TABLES_RC=%ERRORLEVEL% >> S:\eu_pipeline.log
set MODULE_TABLES_INC=S:\codegen-eu\generated\module_tables.inc
set GAME_ID=GEAP8P
call S:\recomp\tools\module-win.bat S:\codegen-eu\generated S:\build\module-eu >> S:\eu_pipeline.log 2>&1
echo MODULE_RC=%ERRORLEVEL% >> S:\eu_pipeline.log
subst S: /D >nul 2>&1
