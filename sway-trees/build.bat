@echo off
rem Builds ngo_sway_trees.dll (32-bit, like the game) and runs the gate's own test. Needs Visual Studio 2022's C++ tools (x86).
setlocal
set "VSWHERE=%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
for /f "usebackq delims=" %%i in (`"%VSWHERE%" -latest -products * -property installationPath`) do set "VS=%%i"
call "%VS%\VC\Auxiliary\Build\vcvarsall.bat" x86 >nul || exit /b 1
cd /d "%~dp0"
if not exist out mkdir out
cl /nologo /O2 /MT /W4 /EHsc test\gate_test.cpp /Fo:out\ /Fe:out\gate_test.exe || exit /b 1
out\gate_test.exe || exit /b 1
cl /nologo /O2 /MT /W4 /LD ngo_sway_trees.cpp /Fo:out\ /Fe:out\ngo_sway_trees.dll /link /NOLOGO /NOIMPLIB /NOEXP /MACHINE:X86 kernel32.lib || exit /b 1
echo built out\ngo_sway_trees.dll
