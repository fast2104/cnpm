@echo off
setlocal
set ROOT=%~dp0
call "%ROOT%compile.bat"
java -cp "%ROOT%out\classes" com.costumerental.MainApp
