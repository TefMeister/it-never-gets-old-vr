@echo off
rem Builds out\test\perk_page_test.exe , starter_kit_test.exe and chems_test.exe (levers 16 to 20, run them as they are) and out\test\toughness_test.exe: the shipped ngo_toughness.cpp with its switches on, in a small program.
setlocal
set "VSWHERE=%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
for /f "usebackq delims=" %%i in (`"%VSWHERE%" -latest -products * -property installationPath`) do set "VS=%%i"
call "%VS%\VC\Auxiliary\Build\vcvarsall.bat" x86 >nul || exit /b 1
cd /d "%~dp0"
if not exist ..\out\test mkdir ..\out\test
powershell -NoProfile -Command "(Get-Content -Raw ..\ngo_toughness.cpp) -replace '(ARMOR_CONDITION_ON|CREATURES_ON)(\s*)= false','$1$2= true' | Set-Content -Encoding ascii ..\out\test\ngo_toughness_on.cpp" || exit /b 1
cl /nologo /O2 /MT /W3 /wd4996 /EHsc /I.. /I..\out\test toughness_test.cpp /Fo:..\out\test\ /Fe:..\out\test\toughness_test.exe /link /NOLOGO /BASE:0x10000000 /FIXED /MACHINE:X86 || exit /b 1
echo built toughness_test.exe
cl /nologo /O2 /MT /W4 /wd4100 /wd4505 perk_page_test.cpp /Fo:..\out\test\ /Fe:..\out\test\perk_page_test.exe /link /NOLOGO /MACHINE:X86 || exit /b 1
echo built perk_page_test.exe
cl /nologo /O2 /MT /W4 /wd4100 /wd4505 starter_kit_test.cpp /Fo:..\out\test\ /Fe:..\out\test\starter_kit_test.exe /link /NOLOGO /MACHINE:X86 || exit /b 1
echo built starter_kit_test.exe
cl /nologo /O2 /MT /W4 /wd4100 /wd4505 chems_test.cpp /Fo:..\out\test\ /Fe:..\out\test\chems_test.exe /link /NOLOGO /MACHINE:X86 || exit /b 1
echo built chems_test.exe
