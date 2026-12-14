# Genera un WAV con una voz de Windows (las voces "OneCore", p. ej. Raúl o Sabina en es-MX).
# Uso: powershell -File tools\voz.ps1 -Texto "Buenos días." -Salida audio\linea1.wav [-Voz Raul]
param([Parameter(Mandatory)][string]$Texto, [Parameter(Mandatory)][string]$Salida, [string]$Voz = 'Raul')

Add-Type -AssemblyName System.Runtime.WindowsRuntime
[void][Windows.Media.SpeechSynthesis.SpeechSynthesizer, Windows.Media.SpeechSynthesis, ContentType = WindowsRuntime]
[void][Windows.Storage.Streams.DataReader, Windows.Storage.Streams, ContentType = WindowsRuntime]

# PowerShell 5.1 no sabe esperar operaciones asíncronas de WinRT: se convierten a Task a mano
$asTask = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
  $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
} | Select-Object -First 1
function Await($operacion, [Type]$tipo) {
  $tarea = $asTask.MakeGenericMethod($tipo).Invoke($null, @($operacion))
  $tarea.Wait() | Out-Null
  $tarea.Result
}

$sintetizador = New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
$elegida = [Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices | Where-Object { $_.DisplayName -like "*$Voz*" } | Select-Object -First 1
if (-not $elegida) { throw "No hay ninguna voz instalada que coincida con '$Voz'" }
$sintetizador.Voice = $elegida

$flujo = Await ($sintetizador.SynthesizeTextToStreamAsync($Texto)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream])
$lector = New-Object Windows.Storage.Streams.DataReader($flujo.GetInputStreamAt(0))
Await ($lector.LoadAsync([uint32]$flujo.Size)) ([uint32]) | Out-Null
$bytes = New-Object byte[] $flujo.Size
$lector.ReadBytes($bytes)

$ruta = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Salida)
New-Item -ItemType Directory -Force (Split-Path $ruta) | Out-Null
[IO.File]::WriteAllBytes($ruta, $bytes)
"listo: $ruta ($($elegida.DisplayName))"
