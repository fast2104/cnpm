$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$mainClasses = Join-Path $root "out\classes"
$testClasses = Join-Path $root "out\test-classes"
& (Join-Path $root "compile.ps1")
New-Item -ItemType Directory -Force -Path $testClasses | Out-Null
$testSources = Get-ChildItem -Recurse -Filter *.java -LiteralPath (Join-Path $root "src\test\java") | ForEach-Object { $_.FullName }
javac -encoding UTF-8 -cp $mainClasses -d $testClasses $testSources
java -cp "$mainClasses;$testClasses" com.costumerental.test.ModuleTestRunner
