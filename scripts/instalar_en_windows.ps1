# Ejecutar en el Windows de Eddy. No necesita contraseñas: el repositorio es público.
$ErrorActionPreference = 'Stop'
$ProjectDestination = 'C:\Users\PC\Documents\COMMALAGA-SEVILLA'
$RepositoryUrl = 'https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA.git'
if (Test-Path $ProjectDestination) {
    if (Get-ChildItem -LiteralPath $ProjectDestination -Force | Select-Object -First 1) {
        throw 'La carpeta ya contiene archivos. Se detiene para no sobrescribirlos. Revisar antes de sincronizar.'
    }
}
$GitCommand = Get-Command git -ErrorAction SilentlyContinue
if ($GitCommand) {
    & git clone $RepositoryUrl $ProjectDestination
    if ($LASTEXITCODE -ne 0) { throw 'No se pudo clonar el repositorio.' }
} else {
    $TemporaryFolder = Join-Path ([System.IO.Path]::GetTempPath()) ('commalaga-' + [guid]::NewGuid().ToString())
    New-Item -ItemType Directory -Path $TemporaryFolder | Out-Null
    $Archive = Join-Path $TemporaryFolder 'main.zip'
    Invoke-WebRequest 'https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/archive/refs/heads/main.zip' -OutFile $Archive
    Expand-Archive -LiteralPath $Archive -DestinationPath $TemporaryFolder
    New-Item -ItemType Directory -Path $ProjectDestination -Force | Out-Null
    Get-ChildItem -LiteralPath (Join-Path $TemporaryFolder 'COMMALAGA-SEVILLA-main') -Force | Copy-Item -Destination $ProjectDestination -Recurse
    Write-Host 'Se descargó una copia ZIP. Para trabajar con ramas, instalar Git y clonar una copia aparte.'
}
Write-Host "Proyecto guardado en $ProjectDestination"
Write-Host 'Para abrirlo: ejecutar ABRIR-WINDOWS.bat dentro de esa carpeta.'
