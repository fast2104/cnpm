$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
& (Join-Path $root "compile.ps1")
java -cp (Join-Path $root "out\classes") com.costumerental.MainApp
