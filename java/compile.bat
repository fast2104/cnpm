@echo off
setlocal
set ROOT=%~dp0
set CLASSES=%ROOT%out\classes
if not exist "%CLASSES%" mkdir "%CLASSES%"
dir /s /b "%ROOT%src\main\java\*.java" > "%ROOT%out\main-sources.txt"
javac -encoding UTF-8 -d "%CLASSES%" @"%ROOT%out\main-sources.txt"
echo Compiled Java app to %CLASSES%
