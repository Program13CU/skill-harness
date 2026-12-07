<#
  voice-forge: instalación de motores.

  Uso:
    powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1
    powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1 -ConClonacion
    powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1 -SoloComprobar

  -ConClonacion instala además XTTS v2 (torch + coqui-tts + modelo): ~2,5 GB.
  Nada de aquí toca la configuración del harness: eso lo hace el registro del
  servidor MCP (ver README.md).
#>
[CmdletBinding()]
param(
  [switch]$ConClonacion,
  [switch]$SoloComprobar
)

$ErrorActionPreference = 'Stop'
$raiz = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $raiz

function Paso($texto) { Write-Host "`n== $texto" -ForegroundColor Cyan }

Paso "Python"
$python = (Get-Command python -ErrorAction SilentlyContinue).Source
if (-not $python) {
  throw "No encuentro python en el PATH. Instala Python 3.10 o superior."
}
& $python -c "import sys; print(sys.version)"
if ($LASTEXITCODE -ne 0) { throw "python no responde." }

Paso "Comprobaciones basicas"
& $python -c @"
import sys, json
sys.path.insert(0, r'$raiz')
from voice_forge import audio, config
from voice_forge import engines
print(json.dumps(audio.diagnostico(), indent=2))
print('datos en', config.home())
for m in engines.estado():
    print(f\"  {m['id']:11s} {'OK ' if m['disponible'] else 'NO '} {m['detalle']}\")
"@

if ($SoloComprobar) { Paso "Solo comprobar: fin"; exit 0 }

Paso "Motores ligeros (edge, sherpa, ffmpeg)"
& $python -m pip install --disable-pip-version-check --no-input -r (Join-Path $raiz 'requirements.txt')

if ($ConClonacion) {
  Paso "Clonacion local XTTS v2 (~2,5 GB; puede tardar bastante)"
  & $python -m pip install --disable-pip-version-check --no-input -r (Join-Path $raiz 'requirements-clonacion.txt')
}

Paso "Prueba de humo"
& $python (Join-Path $raiz 'scripts\smoke_test.py')
$codigo = $LASTEXITCODE

Paso "Siguiente paso"
Write-Host "Registra el servidor MCP en el harness con el comando que imprime:" -ForegroundColor Yellow
Write-Host "  python `"$raiz\scripts\registrar_mcp.py`" --mostrar" -ForegroundColor Gray
exit $codigo
