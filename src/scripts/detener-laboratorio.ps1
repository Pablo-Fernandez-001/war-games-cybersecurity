$ErrorActionPreference = "Stop"
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Set-Location $root

& docker compose down
if ($LASTEXITCODE -ne 0) {
    throw "No se pudieron detener los servicios del proyecto."
}

Write-Output "Servicios del laboratorio detenidos. No se eliminaron imágenes ni volúmenes."
