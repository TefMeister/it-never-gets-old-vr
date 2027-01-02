@echo off
rem Builds ngo_fast_cores.dll (32-bit, like the game) and runs the choice's own test. Needs Visual Studio 2022's C++ tools (x86).
setlocal
set "VSWHERE=%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
for /f "usebackq delims=" %%i in (`"%VSWHERE%" -latest -products * -property installationPath`) do set "VS=%%i"
call "%VS%\VC\Auxiliary\Build\vcvarsall.bat" x86 >nul || exit /b 1
cd /d "%~dp0"
if not exist out mkdir out
cl /nologo /O2 /MT /W4 /EHsc test\pick_test.cpp /Fo:out\ /Fe:out\pick_test.exe || exit /b 1
out\pick_test.exe || exit /b 1
cl /nologo /O2 /MT /W4 /LD ngo_fast_cores.cpp /Fo:out\ /Fe:out\ngo_fast_cores.dll /link /NOLOGO /NOIMPLIB /NOEXP /MACHINE:X86 kernel32.lib || exit /b 1
echo built out\ngo_fast_cores.dll
