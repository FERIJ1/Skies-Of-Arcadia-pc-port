@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=%~dp0tools\bin;%~dp0tools\ninja;%~dp0tools\cmake\cmake-4.5.1-windows-x86_64\bin;%PATH%"
cd /d "%~dp0recomp\build\dolrecomp"
ninja -v -j 1 dolrecomp
echo RC=%ERRORLEVEL%
