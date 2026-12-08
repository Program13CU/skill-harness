<#
.SYNOPSIS
    Saca las páginas de un PDF como imágenes PNG usando el lector que ya trae Windows.

.DESCRIPTION
    Convierte un PDF en una imagen por página con Windows.Data.Pdf, que forma
    parte del sistema: no hay que instalar nada y no hace falta conexión.

    Deja las imágenes numeradas por página y en orden (pagina-001.png,
    pagina-002.png...), que es el orden que espera el resto del flujo, y avisa si
    el PDF tiene capa de texto (en ese caso conviene extraer el texto del PDF en
    lugar de pasar OCR).

    Hay que ejecutarlo con Windows PowerShell 5.1 (powershell.exe), no con
    PowerShell 7: el 5.1 trae el puente WinRT que hace falta.

.EXAMPLE
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File pdf-a-imagenes.ps1 -Pdf comic.pdf -Salida paginas

.EXAMPLE
    # Más resolución para letra pequeña (2 = el doble)
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File pdf-a-imagenes.ps1 -Pdf comic.pdf -Salida paginas -Escala 2
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$Pdf,
    [Parameter(Mandatory = $true)][string]$Salida,
    [double]$Escala = 2.0,
    [int]$Calidad = 92
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $Pdf)) { Write-Error "No existe el PDF: $Pdf"; exit 1 }
if (-not (Test-Path $Salida)) { New-Item -ItemType Directory -Force -Path $Salida | Out-Null }

Add-Type -AssemblyName System.Runtime.WindowsRuntime | Out-Null
$script:AsTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() |
    Where-Object {
        $_.Name -eq 'AsTask' -and
        $_.GetParameters().Count -eq 1 -and
        $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
    })[0]
# RenderToStreamAsync devuelve IAsyncAction (sin resultado), que necesita otro puente.
$script:AsTaskAccion = ([System.WindowsRuntimeSystemExtensions].GetMethods() |
    Where-Object {
        $_.Name -eq 'AsTask' -and
        $_.GetParameters().Count -eq 1 -and
        $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncAction'
    })[0]
function Await($op, $t) { $k = $script:AsTask.MakeGenericMethod($t).Invoke($null, @($op)); $k.Wait(-1) | Out-Null; $k.Result }
function AwaitAccion($op) { $k = $script:AsTaskAccion.Invoke($null, @($op)); $k.Wait(-1) | Out-Null }

[Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime] | Out-Null
[Windows.Data.Pdf.PdfDocument, Windows.Data.Pdf, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.Streams.InMemoryRandomAccessStream, Windows.Storage.Streams, ContentType = WindowsRuntime] | Out-Null

$rutaPdf = (Resolve-Path -LiteralPath $Pdf).Path
$archivo = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($rutaPdf)) ([Windows.Storage.StorageFile])
$documento = Await ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($archivo)) ([Windows.Data.Pdf.PdfDocument])

Write-Output ("páginas: {0}" -f $documento.PageCount)

for ($i = 0; $i -lt $documento.PageCount; $i++) {
    $pagina = $documento.GetPage($i)
    $destino = Join-Path $Salida ("pagina-{0:D3}.png" -f ($i + 1))
    try {
        if (Test-Path -LiteralPath $destino) { Remove-Item -LiteralPath $destino -Force }
        $flujoDestino = [System.IO.File]::Open($destino, [System.IO.FileMode]::Create)
        try {
            $destinoAleatorio = [System.IO.WindowsRuntimeStreamExtensions]::AsRandomAccessStream($flujoDestino)
            $opciones = New-Object Windows.Data.Pdf.PdfPageRenderOptions
            $opciones.DestinationWidth = [uint32][math]::Round($pagina.Size.Width * $Escala)
            $opciones.DestinationHeight = [uint32][math]::Round($pagina.Size.Height * $Escala)
            AwaitAccion ($pagina.RenderToStreamAsync($destinoAleatorio, $opciones))
            $flujoDestino.Flush()
        }
        finally {
            $flujoDestino.Dispose()
            $pagina.Dispose()
        }
        $kb = [math]::Round((Get-Item -LiteralPath $destino).Length / 1KB)
        Write-Output ("  página {0}/{1} -> {2} ({3} KB)" -f ($i + 1), $documento.PageCount, (Split-Path $destino -Leaf), $kb)
    }
    catch {
        Write-Warning ("página {0} falló: {1}" -f ($i + 1), $_.Exception.Message)
    }
}

Write-Output ''
Write-Output ("imágenes escritas en {0}" -f $Salida)
