@echo off
setlocal
subst S: "%~dp0." >nul 2>&1
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=S:\tools\bin;S:\tools\ninja;S:\tools\cmake\cmake-4.5.1-windows-x86_64\bin;%PATH%"
cd /d S:\recomp
cmake -S lib/ModernGekko/vendor/dolphin/DolRecomp -B build/dolrecomp -G Ninja -DCMAKE_BUILD_TYPE=Release -DDOLRECOMP_ENABLE_LLVM=ON -DLLVM_DIR="S:\tools\clang+llvm-20.1.8-x86_64-pc-windows-msvc\lib\cmake\llvm" > S:\dolrecomp_build.log 2>&1
echo CONFIG_RC=%ERRORLEVEL% >> S:\dolrecomp_build.log
cmake --build build/dolrecomp --target dolrecomp -j 8 >> S:\dolrecomp_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> S:\dolrecomp_build.log
subst S: /D >nul 2>&1
