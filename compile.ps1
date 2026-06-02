$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$classes = Join-Path $root "out\classes"
New-Item -ItemType Directory -Force -Path $classes | Out-Null
$sources = Get-ChildItem -Recurse -Filter *.java -LiteralPath (Join-Path $root "src\main\java") | ForEach-Object { $_.FullName }
javac -encoding UTF-8 -d $classes $sources
Write-Host "Compiled Java app to $classes"
