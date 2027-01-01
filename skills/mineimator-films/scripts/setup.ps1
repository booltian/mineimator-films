# Gets everything the films need. Without -Install it only looks and says what is missing.
#   powershell -ExecutionPolicy Bypass -File setup.ps1
#   powershell -ExecutionPolicy Bypass -File setup.ps1 -Install      installs git, uv and ffmpeg with winget and unpacks Mine-imator in Documents
param([switch]$Install, [string]$Folder = (Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Mine-imator'))
$ErrorActionPreference = 'Stop'
$release = 'https://api.github.com/repos/mbandersmc/Mine-imator-2.0.2-Continuation-Build/releases/tags/1.0.14'
$missing = @()

function Test-Tool($name, $id) {
    if (Get-Command $name -ErrorAction SilentlyContinue) { Write-Output "OK       $name"; return }
    if ($Install) {
        Write-Output "GETTING  $name ($id)"
        winget install --id $id -e --accept-source-agreements --accept-package-agreements | Out-Null
        if ($LASTEXITCODE) { throw "winget could not install $id" }
        Write-Output "OK       $name, after a restart of Claude Code"
    } else { Write-Output "MISSING  ${name}: winget install --id $id -e"; $script:missing += $name }
}
Test-Tool git Git.Git
Test-Tool uv astral-sh.uv
Test-Tool ffmpeg Gyan.FFmpeg

$places = @($env:MINEIMATOR_DIR, (Get-Location).Path, $Folder, [Environment]::GetFolderPath('MyDocuments'), [Environment]::GetFolderPath('Desktop'), "$HOME\Downloads", 'C:\', $env:ProgramFiles) | Where-Object { $_ -and (Test-Path $_) }
$exe = $places | ForEach-Object { Get-ChildItem $_ -Filter 'Mine-imator.exe' -Recurse -Depth 2 -ErrorAction SilentlyContinue } | Select-Object -First 1
if ($exe) { Write-Output "OK       Mine-imator: $($exe.DirectoryName)" }
elseif ($Install) {
    $zip = (Invoke-RestMethod $release).assets | Where-Object { $_.name -like '*win-x64.zip' } | Select-Object -First 1
    Write-Output "GETTING  $($zip.name), $([math]::Round($zip.size / 1MB)) MB"
    $file = Join-Path $env:TEMP $zip.name
    Invoke-WebRequest $zip.browser_download_url -OutFile $file -UseBasicParsing
    # The hash of the file this was tested with: a broken or swapped download is never unpacked
    if ((Get-FileHash $file -Algorithm SHA256).Hash -ne '990b62d9a88fa8f2c085e83f070eaf991fa15c29f7c5f070a3ae2ad4524eb19d') {
        $size = (Get-Item $file).Length
        Remove-Item $file
        throw "The downloaded Mine-imator is not the file that was tested ($size bytes instead of 32966828, or other contents). It was deleted and nothing was unpacked. Try again; if it stays like this, don't install it."
    }
    Expand-Archive $file $Folder
    $exe = Get-ChildItem $Folder -Filter 'Mine-imator.exe' -Recurse | Select-Object -First 1
    Write-Output "OK       Mine-imator: $($exe.DirectoryName)"
} else { Write-Output "MISSING  Mine-imator 2.0.2 Continuation Build 1.0.14: https://github.com/mbandersmc/Mine-imator-2.0.2-Continuation-Build/releases/tag/1.0.14"; $missing += 'Mine-imator' }

if (Test-Path "$env:APPDATA\Mine-imator\Minecraft_unzip") { Write-Output 'OK       Mine-imator has been started once' }
else { Write-Output 'TO DO    start Mine-imator once by hand, let it finish loading, and close it'; $missing += 'first start' }
$jar = Get-ChildItem "$env:APPDATA\.minecraft\versions" -Filter *.jar -Recurse -Depth 1 -ErrorAction SilentlyContinue | Select-Object -First 1
if ($jar) { Write-Output "OK       Minecraft Java: $($jar.BaseName)" } else { Write-Output 'OPTIONAL Minecraft Java Edition, started once: only for real villages and newer blocks' }
if ($missing) { Write-Output "`nStill needed: $($missing -join ', ')"; exit 1 }
Write-Output "`nReady."
