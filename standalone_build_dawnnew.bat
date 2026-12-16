@echo off
subst S: "%~dp0." >nul 2>&1
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=S:\tools\bin;S:\tools\ninja;S:\tools\cmake\cmake-4.5.1-windows-x86_64\bin;%PATH%"
cd /d S:\
if exist build\standalone-release rmdir /s /q build\standalone-release
mkdir build\standalone-release
echo ==== CONFIGURE %DATE% %TIME% > S:\standalone_build_dawnnew.log
cmake -S recomp\standalone -B build\standalone-release -G Ninja -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=OFF -DSKIES_DAWN_PROVIDER=package -DAURORA_DAWN_VERSION=v20260807.225922 -DSKIES_RELEASE_DISC_IDS=GEAP8P -DSKIES_RELEASE_DOL_PATCHES=S:\skies-widescreen-eu.dolpatch >> S:\standalone_build_dawnnew.log 2>&1
echo CONFIG_RC=%ERRORLEVEL% >> S:\standalone_build_dawnnew.log
if not %ERRORLEVEL%==0 exit /b 1
cmake --build build\standalone-release --target skies-standalone -j 8 >> S:\standalone_build_dawnnew.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> S:\standalone_build_dawnnew.log
subst S: /D >nul 2>&1
