@echo off
setlocal
set ROOT=%~dp0
set MAIN_CLASSES=%ROOT%out\classes
set TEST_CLASSES=%ROOT%out\test-classes
call "%ROOT%compile.bat"
if not exist "%TEST_CLASSES%" mkdir "%TEST_CLASSES%"
dir /s /b "%ROOT%src\test\java\*.java" > "%ROOT%out\test-sources.txt"
javac -encoding UTF-8 -cp "%MAIN_CLASSES%" -d "%TEST_CLASSES%" @"%ROOT%out\test-sources.txt"
java -cp "%MAIN_CLASSES%;%TEST_CLASSES%" com.costumerental.test.ModuleTestRunner
