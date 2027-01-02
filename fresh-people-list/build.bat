@echo off
rem Builds ngo_fresh_list.dll (32-bit, like the game). Needs Visual Studio 2022's C++ tools (x86).
rem Its test wants the VR mod's own files:  out\find_test.exe <new TTWVR.dll> 1 <older TTWVR.dll> 0
setlocal
set "VSWHERE=%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
for /f "usebackq delims=" %%i in (`"%VSWHERE%" -latest -products * -property installationPath`) do set "VS=%%i"
call "%VS%\VC\Auxiliary\Build\vcvarsall.bat" x86 >nul || exit /b 1
cd /d "%~dp0"
if not exist out mkdir out
cl /nologo /O2 /MT /W4 /EHsc /D_CRT_SECURE_NO_WARNINGS test\find_test.cpp /Fo:out\ /Fe:out\find_test.exe || exit /b 1
cl /nologo /O2 /MT /W4 /LD ngo_fresh_list.cpp /Fo:out\ /Fe:out\ngo_fresh_list.dll /link /NOLOGO /NOIMPLIB /NOEXP /MACHINE:X86 kernel32.lib || exit /b 1
echo built out\ngo_fresh_list.dll
