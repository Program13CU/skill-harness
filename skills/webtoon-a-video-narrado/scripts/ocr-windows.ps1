<#
.SYNOPSIS
    OCR con el motor que ya trae Windows: sin instalar nada y sin descargar modelos.

.DESCRIPTION
    Lee el texto dibujado dentro de una imagen (bocadillos de cÃ³mic, rÃ³tulos,
    onomatopeyas) usando Windows.Media.Ocr, que forma parte del sistema.

    Por quÃ© esta vÃ­a: no hay que instalar ningÃºn motor, no hay binarios externos,
    no se descarga nada y no hace falta conexiÃ³n. Los idiomas que reconoce son los
    que Windows tenga instalados para OCR (se ven con -ListarIdiomas). Para
    japonÃ©s o chino hay que aÃ±adir el paquete de idioma en Windows; para texto
    manuscrito o letra muy decorada, esto no sirve.

    Hay que ejecutarlo con Windows PowerShell 5.1 (powershell.exe), no con
    PowerShell 7: el 5.1 trae el puente WinRT que hace falta.

.EXAMPLE
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File ocr-windows.ps1 -Imagen pagina.jpg

.EXAMPLE
    # Todas las pÃ¡ginas de una carpeta, en un JSON por pÃ¡gina, en orden de nombre
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File ocr-windows.ps1 -Carpeta paginas -Salida texto

.EXAMPLE
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File ocr-windows.ps1 -ListarIdiomas
#>
[CmdletBinding()]
param(
    [string]$Imagen,

    [string]$Carpeta,

    [string]$Patron = '*.png',

    [string]$Idioma,

    [string]$Salida,

    [switch]$ListarIdiomas
)

$ErrorActionPreference = 'Stop'

# â”€â”€ Puente WinRT â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
Add-Type -AssemblyName System.Runtime.WindowsRuntime | Out-Null

$script:AsTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() |
    Where-Object {
        $_.Name -eq 'AsTask' -and
        $_.GetParameters().Count -eq 1 -and
        $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
    })[0]

function Await($operacion, $tipoResultado) {
    $tarea = $script:AsTask.MakeGenericMethod($tipoResultado).Invoke($null, @($operacion))
    $tarea.Wait(-1) | Out-Null
    $tarea.Result
}

[Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics.Imaging, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapPixelFormat, Windows.Graphics.Imaging, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapAlphaMode, Windows.Graphics.Imaging, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrEngine, Windows.Media.Ocr, ContentType = WindowsRuntime] | Out-Null

if ($ListarIdiomas) {
    $idiomas = [Windows.Media.Ocr.OcrEngine]::AvailableRecognizerLanguages
    if (-not $idiomas -or $idiomas.Count -eq 0) {
        Write-Output 'No hay ningÃºn idioma de OCR instalado en Windows.'
        exit 1
    }
    foreach ($i in $idiomas) { Write-Output ("{0}`t{1}" -f $i.LanguageTag, $i.DisplayName) }
    exit 0
}

$motor = $null
if ($Idioma) {
    $lengua = New-Object Windows.Globalization.Language($Idioma)
    $motor = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage($lengua)
    if (-not $motor) {
        Write-Error "Windows no tiene OCR para el idioma '$Idioma'. MÃ­ralos con -ListarIdiomas."
        exit 1
    }
}
else {
    $motor = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
    if (-not $motor) {
        Write-Error 'Windows no tiene ningÃºn OCR para los idiomas del usuario. Usa -Idioma o instala el paquete de idioma.'
        exit 1
    }
}

function Leer-Imagen([string]$ruta) {
    $archivo = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($ruta)) ([Windows.Storage.StorageFile])
    $flujo = Await ($archivo.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
    try {
        $decodificador = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($flujo)) ([Windows.Graphics.Imaging.BitmapDecoder])
        # El OCR de Windows exige el mapa de bits en BGRA8: con el formato nativo
        # del fichero detecta una fracciÃ³n del texto (o casi nada) sin avisar.
        $mapa = Await ($decodificador.GetSoftwareBitmapAsync(
                [Windows.Graphics.Imaging.BitmapPixelFormat]::Bgra8,
                [Windows.Graphics.Imaging.BitmapAlphaMode]::Premultiplied)) ([Windows.Graphics.Imaging.SoftwareBitmap])
        $resultado = Await ($motor.RecognizeAsync($mapa)) ([Windows.Media.Ocr.OcrResult])

        # El motor devuelve las lÃ­neas ya en orden de lectura (arriba abajo y, en
        # cada franja, de izquierda a derecha). No se piden las cajas: la
        # proyecciÃ³n de esa estructura WinRT desde PowerShell es frÃ¡gil y no
        # aporta nada para extraer el texto de los bocadillos.
        $lineas = @()
        foreach ($linea in $resultado.Lines) {
            $texto = $linea.Text
            if ($texto) { $lineas += $texto.Trim() }
        }
        return $lineas
    }
    finally {
        if ($flujo) { $flujo.Dispose() }
    }
}

function Texto-Plano($lineas) {
    ($lineas -join "`n")
}

if ($Imagen) {
    if (-not (Test-Path -LiteralPath $Imagen)) { Write-Error "No existe: $Imagen"; exit 1 }
    $ruta = (Resolve-Path -LiteralPath $Imagen).Path
    $lineas = Leer-Imagen $ruta
    if ($Salida) {
        $destino = if ([System.IO.Path]::GetExtension($Salida) -eq '.json') { $Salida } else { Join-Path $Salida ([System.IO.Path]::GetFileNameWithoutExtension($ruta) + '.json') }
        $carpetaDestino = Split-Path -Parent $destino
        if ($carpetaDestino -and -not (Test-Path $carpetaDestino)) { New-Item -ItemType Directory -Force -Path $carpetaDestino | Out-Null }
        [pscustomobject]@{
            imagen  = [System.IO.Path]::GetFileName($ruta)
            idioma  = $motor.RecognizerLanguage.LanguageTag
            lineas  = $lineas
            texto   = Texto-Plano $lineas
        } | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $destino -Encoding UTF8
        Write-Output "escrito: $destino"
    }
    else {
        Texto-Plano $lineas
    }
    exit 0
}

# â”€â”€ Carpeta completa â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
if (-not $Carpeta) {
    Write-Error 'Indica -Imagen <fichero>, -Carpeta <carpeta> o -ListarIdiomas.'
    exit 1
}
if (-not (Test-Path -LiteralPath $Carpeta)) { Write-Error "No existe la carpeta: $Carpeta"; exit 1 }
$destinoCarpeta = if ($Salida) { $Salida } else { Join-Path $Carpeta 'ocr' }
if (-not (Test-Path $destinoCarpeta)) { New-Item -ItemType Directory -Force -Path $destinoCarpeta | Out-Null }

$imagenes = Get-ChildItem -LiteralPath $Carpeta -Filter $Patron -File | Sort-Object Name
if (-not $imagenes) { Write-Error "No hay imÃ¡genes con el patrÃ³n $Patron en $Carpeta"; exit 1 }

$total = 0
foreach ($img in $imagenes) {
    $lineas = Leer-Imagen $img.FullName
    $destino = Join-Path $destinoCarpeta ($img.BaseName + '.json')
    [pscustomobject]@{
        imagen = $img.Name
        idioma = $motor.RecognizerLanguage.LanguageTag
        lineas = $lineas
        texto  = Texto-Plano $lineas
    } | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $destino -Encoding UTF8
    $total += $lineas.Count
    Write-Output ("{0}: {1} lÃ­neas" -f $img.Name, $lineas.Count)
}
Write-Output ''
Write-Output ("pÃ¡ginas: {0} | lÃ­neas de texto: {1} | salida: {2}" -f $imagenes.Count, $total, $destinoCarpeta)
