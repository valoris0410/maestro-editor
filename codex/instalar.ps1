# Instalador del agente de video para Codex (Windows 10/11).
# Uso: abrir PowerShell en esta carpeta (codex) y correr:
#   powershell -ExecutionPolicy Bypass -File instalar.ps1
# Instala Node.js, ffmpeg, Python 3.12 y Google Chrome (si faltan), las dependencias de los scripts,
# Whisper para los tiempos de cada palabra (baja un modelo de ~1,6 GB) y una biblioteca de efectos de sonido de respaldo.
# Se puede correr de nuevo: lo que ya esta, lo saltea. Necesita internet. Tarda 10-25 minutos la primera vez.
# (Sin tildes a proposito: PowerShell 5.1 lee los scripts sin BOM como ANSI.)
$ErrorActionPreference = "Continue"
$K = Split-Path -Parent $MyInvocation.MyCommand.Path
$REPO = Split-Path -Parent $K
$LOG = Join-Path $K "instalar-log.txt"
Start-Transcript -Path $LOG -Force | Out-Null
$fallas = @()
function Paso($t) { Write-Host "`n== $t" -ForegroundColor Cyan }
function Refrescar-Path { $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User") }
function Winget($id, $prueba) {
  if (& $prueba) { Write-Host "  ya instalado: $id"; return }
  Write-Host "  instalando $id ..."
  winget install --id $id -e --silent --accept-package-agreements --accept-source-agreements | Out-Host
  Refrescar-Path
  if (-not (& $prueba)) { $script:fallas += "No se pudo instalar $id (instalarlo a mano y volver a correr)" }
}
Write-Host "Agente de video para Codex - instalacion en: $K"
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) { Write-Host "Falta winget (App Installer de Microsoft Store). Instalarlo y volver a correr." -ForegroundColor Red; Stop-Transcript | Out-Null; exit 1 }

Paso "1/5 Programas (winget)"
Winget "OpenJS.NodeJS.LTS"  { [bool](Get-Command node -ErrorAction SilentlyContinue) }
Winget "Gyan.FFmpeg"        { [bool](Get-Command ffmpeg -ErrorAction SilentlyContinue) }
Winget "Python.Python.3.12" { Test-Path "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" }
Winget "Google.Chrome.EXE"  { (Test-Path "C:\Program Files\Google\Chrome\Application\chrome.exe") -or (Test-Path "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe") }
Refrescar-Path
$PY = "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"
if (-not (Test-Path $PY)) { $PY = (Get-Command python -ErrorAction SilentlyContinue).Source }

Paso "2/5 Dependencias de los scripts (npm)"
Push-Location $K; npm install --no-fund --no-audit | Out-Host; Pop-Location
if (-not (Test-Path (Join-Path $K "node_modules\puppeteer-core"))) { $fallas += "npm install fallo (puppeteer-core)" }
if (-not (Test-Path (Join-Path $K "node_modules\msedge-tts"))) { $fallas += "npm install fallo (msedge-tts)" }

Paso "3/5 Whisper (tiempos por palabra en espanol)"
$WD = Join-Path $K "herramientas\whisper"
$WPY = Join-Path $WD "venv\Scripts\python.exe"
if (-not (Test-Path $WPY)) { & $PY -m venv (Join-Path $WD "venv") }
if (Test-Path $WPY) {
  & $WPY -m pip install --quiet --disable-pip-version-check -r (Join-Path $WD "requirements.txt")
  Write-Host "  bajando el modelo large-v3-turbo (~1,6 GB, una sola vez)..."
  & $WPY -c "import os; from faster_whisper import WhisperModel; d=os.path.join(r'$WD','modelos'); WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',download_root=d); print('  modelo listo')"
  if ($LASTEXITCODE -ne 0) { $fallas += "No se pudo bajar el modelo de Whisper (se reintenta solo en la primera transcripcion)" }
} else { $fallas += "No se pudo crear el entorno de Python de Whisper" }

Paso "4/5 Efectos de sonido de respaldo"
$SFX = Join-Path $REPO "herramientas\Efectos de sonido"
if (-not (Test-Path (Join-Path $SFX "biblioteca-sintetica"))) { Push-Location $SFX; node generar-sfx.mjs | Out-Host; Pop-Location }
if (Test-Path (Join-Path $SFX "biblioteca-sintetica")) { Write-Host "  listos (para sonidos reales de Pixabay, ver README)" } else { $fallas += "No se generaron los efectos de respaldo" }

Paso "5/5 Chequeo final"
foreach ($c in "node", "npm", "ffmpeg", "ffprobe") { if (Get-Command $c -ErrorAction SilentlyContinue) { Write-Host "  OK  $c" } else { Write-Host "  FALTA $c"; $fallas += "Falta $c" } }
if (Test-Path $WPY) { Write-Host "  OK  Whisper" }

if ($fallas.Count -eq 0) { Write-Host "`nTODO LISTO." -ForegroundColor Green } else { Write-Host "`nTermino con avisos:" -ForegroundColor Yellow; $fallas | ForEach-Object { Write-Host "  - $_" -ForegroundColor Yellow } }
Write-Host "Ahora abri Codex en esta carpeta ($K) y pedile un video. Ejemplos en README.md."
Write-Host "Prueba rapida: node estilos\personaje-ia\armar.mjs estilos\personaje-ia\ejemplo --prueba 1,6,12"
Write-Host "Registro completo: $LOG"
Stop-Transcript | Out-Null
