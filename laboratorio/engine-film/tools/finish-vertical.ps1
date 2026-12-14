# Renders the native vertical 9:16 (1080×1920) cut for phones (scenes/v/) in both languages at 30 fps, with
# captions, and joins each with its soundtrack. Run from a normal PowerShell window:
#   powershell -ExecutionPolicy Bypass -File "C:\Users\Jonathan Paredes\Documents\OpusVideos\engine-film\tools\finish-vertical.ps1"
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
$ffmpeg = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe" | Select-Object -First 1 -ExpandProperty FullName
New-Item -ItemType Directory -Force out | Out-Null

foreach ($lang in 'en', 'es') {
  Write-Host "`n== Rendering vertical video ($lang) ==" -ForegroundColor Cyan
  node tools/render.mjs --fps 30 --workers 3 --query "lang=$lang&vertical=1" --out "out/video-vertical-$lang.mp4"
  if ($LASTEXITCODE -ne 0) { throw "render failed ($lang)" }
  Write-Host "== Adding soundtrack ($lang) ==" -ForegroundColor Cyan
  & $ffmpeg -y -hide_banner -loglevel error -i "out/video-vertical-$lang.mp4" -i "audio/mix-$lang.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart "out/BidFlow engine - $lang (vertical).mp4"
  if ($LASTEXITCODE -ne 0) { throw "mux failed ($lang)" }
}
Write-Host "`nDone:" -ForegroundColor Green
Get-ChildItem "out/BidFlow engine - * (vertical).mp4" | Select-Object Name, @{n='MB'; e={[math]::Round($_.Length / 1MB, 1)}}
