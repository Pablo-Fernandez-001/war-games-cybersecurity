param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("red", "blue", "purple")]
    [string]$Equipo,

    [Parameter(Mandatory = $true)]
    [ValidatePattern("^\d{2}$")]
    [string]$Numero
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$labRoot = Join-Path $root $Equipo
$metadataPath = Get-ChildItem -LiteralPath $labRoot -Directory |
    Where-Object { $_.Name -like "$Numero-*" } |
    ForEach-Object { Join-Path $_.FullName "lab.json" } |
    Where-Object { Test-Path -LiteralPath $_ } |
    Select-Object -First 1

if (-not $metadataPath) {
    throw "No existe el laboratorio $Equipo/$Numero."
}

$lab = Get-Content -Raw -LiteralPath $metadataPath | ConvertFrom-Json
if ($lab.team -ne $Equipo -or $lab.number -ne $Numero) {
    throw "Los metadatos no coinciden con la ruta solicitada."
}

Write-Output "Laboratorio: $($lab.title)"
Write-Output "Dificultad real: $($lab.difficulty)"
Write-Output "Profundidad profesional: $($lab.professional_depth)"
Write-Output "Ruta de certificación: $($lab.certification_track)"
if ($lab.certification_focus) {
    Write-Output "Foco orientativo del reto: $($lab.certification_focus)"
}
Write-Output "Tiempo estimado: $($lab.estimated_minutes) minutos"
Write-Output "Prerrequisitos: $($lab.prerequisites)"
Write-Output "Modalidad: $($lab.mode)"

if ($lab.mode -eq "offline") {
    & $env:ComSpec /c 'docker info --format "{{.ServerVersion}}" >nul 2>nul'
    if ($LASTEXITCODE -eq 0) {
        Set-Location $root
        & docker compose down
        if ($LASTEXITCODE -ne 0) {
            throw "No se pudieron detener los servicios anteriores del proyecto."
        }
    }
    Write-Output "El laboratorio $Equipo/$Numero es offline/tabletop y no inicia contenedores."
    Write-Output "Lee: $($metadataPath | Split-Path -Parent)\GUIA.md"
    exit 0
}

if (-not $lab.compose_profile -or -not $lab.services -or $lab.services.Count -eq 0) {
    throw "Falta el perfil o los servicios Compose del laboratorio."
}

Set-Location $root
& docker compose config --quiet
if ($LASTEXITCODE -ne 0) {
    throw "La configuración Compose no es válida."
}

Write-Output "Deteniendo los servicios anteriores de este proyecto para ejecutar un solo laboratorio..."
& docker compose down
if ($LASTEXITCODE -ne 0) {
    throw "No se pudieron detener los servicios anteriores del proyecto."
}

if ($lab.services -contains "blue-analyzer") {
    & docker compose --profile $lab.compose_profile run --rm blue-analyzer
    if ($LASTEXITCODE -ne 0) {
        throw "Falló el analizador Blue del laboratorio."
    }
    Write-Output "El analizador terminó; no dejó contenedores del laboratorio ejecutándose."
    exit 0
}

& docker compose --profile $lab.compose_profile up --build -d $lab.services
if ($LASTEXITCODE -ne 0) {
    throw "No se pudo iniciar el laboratorio $Equipo/$Numero."
}

Write-Output "Laboratorio $Equipo/$Numero iniciado. Contenedores activos:"
& docker compose ps
if ($LASTEXITCODE -ne 0) {
    throw "No se pudo consultar el estado de los servicios."
}
