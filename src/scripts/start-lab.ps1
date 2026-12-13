param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("red", "blue", "purple")]
    [string]$Team,

    [Parameter(Mandatory = $true)]
    [ValidatePattern("^\d{2}$")]
    [string]$Number
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$labRoot = Join-Path $root $Team
$metadataPath = Get-ChildItem -LiteralPath $labRoot -Directory |
    Where-Object { $_.Name -like "$Number-*" } |
    ForEach-Object { Join-Path $_.FullName "lab.json" } |
    Where-Object { Test-Path -LiteralPath $_ } |
    Select-Object -First 1

if (-not $metadataPath) {
    throw "Lab $Team/$Number does not exist."
}

$lab = Get-Content -Raw -LiteralPath $metadataPath | ConvertFrom-Json
if ($lab.team -ne $Team -or $lab.number -ne $Number) {
    throw "Lab metadata does not match the requested path."
}

Write-Output "Lab: $($lab.title)"
Write-Output "Lab difficulty: $($lab.difficulty)"
Write-Output "Demonstrated professional depth: $($lab.professional_depth)"
if ($lab.expert_extension) {
    Write-Output "Expert extension: $($lab.expert_extension.rating) (provisional optional stretch)"
}
Write-Output "Suggested certification path: $($lab.certification_track)"
if ($lab.certification_focus) {
    Write-Output "Suggested lab focus: $($lab.certification_focus)"
}
Write-Output "Estimated time: $($lab.estimated_minutes) minutes"
Write-Output "Prerequisites: $($lab.prerequisites)"
Write-Output "Mode: $($lab.mode)"

if ($lab.mode -eq "offline") {
    & $env:ComSpec /c 'docker info --format "{{.ServerVersion}}" >nul 2>nul'
    if ($LASTEXITCODE -eq 0) {
        Set-Location $root
        & docker compose down
        if ($LASTEXITCODE -ne 0) {
            throw "Could not stop the project's previous services."
        }
    }
    Write-Output "Lab $Team/$Number is offline/tabletop and does not start containers."
    Write-Output "Read: $($metadataPath | Split-Path -Parent)\GUIDE.md"
    exit 0
}

if (-not $lab.compose_profile -or -not $lab.services -or $lab.services.Count -eq 0) {
    throw "The lab is missing its Compose profile or services."
}

Set-Location $root
& docker compose config --quiet
if ($LASTEXITCODE -ne 0) {
    throw "The Compose configuration is invalid."
}

Write-Output "Stopping this project's previous services so only one lab runs..."
& docker compose down
if ($LASTEXITCODE -ne 0) {
    throw "Could not stop the project's previous services."
}

if ($lab.services -contains "blue-analyzer") {
    & docker compose --profile $lab.compose_profile run --rm blue-analyzer
    if ($LASTEXITCODE -ne 0) {
        throw "The lab's Blue analyzer failed."
    }
    Write-Output "The analyzer finished; no lab containers remain running."
    exit 0
}

$simulatorService = @($lab.services) |
    Where-Object { $_ -like "behavior-sim-*" } |
    Select-Object -First 1
if ($simulatorService) {
    & docker compose --profile $lab.compose_profile run --build --rm $simulatorService
    if ($LASTEXITCODE -ne 0) {
        throw "The behavior simulation failed."
    }
    Write-Output "The simulation finished; no lab containers remain running."
    exit 0
}

& docker compose --profile $lab.compose_profile up --build -d $lab.services
if ($LASTEXITCODE -ne 0) {
    throw "Could not start lab $Team/$Number."
}

Write-Output "Lab $Team/$Number started. Active containers:"
& docker compose ps
if ($LASTEXITCODE -ne 0) {
    throw "Could not query service status."
}
