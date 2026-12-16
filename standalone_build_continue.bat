@echo off
subst S: "%~dp0." >nul 2>&1
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=S:\tools\bin;S:\tools\ninja;S:\tools\cmake\cmake-4.5.1-windows-x86_64\bin;%PATH%"
cd /d S:\
cmake --build build\standalone-release --target skies-standalone -j 8 >> S:\standalone_build_dawnnew.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> S:\standalone_build_dawnnew.log
subst S: /D >nul 2>&1
