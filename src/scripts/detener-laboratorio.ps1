$ErrorActionPreference = "Stop"
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Set-Location $root

& docker compose down
if ($LASTEXITCODE -ne 0) {
    throw "Could not stop the project's services."
}

Write-Output "Lab services stopped. Images and volumes were not removed."
