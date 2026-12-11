# Ejercicio 2 (Pipeline): versión para Windows (PowerShell).
# Uso: .\exportar_todo.ps1   (ajustar $Aseprite si no está en el PATH)
$Aseprite = "C:\Program Files\Aseprite\Aseprite.exe"
$Origen   = "arte\fuentes"
$Destino  = "arte\exportados"

$archivos = Get-ChildItem -Path $Origen -Recurse -Filter *.aseprite
$count = 0

foreach ($f in $archivos) {
    $rel = $f.FullName.Substring((Resolve-Path $Origen).Path.Length + 1)
    $out = Join-Path $Destino ($rel -replace '\.aseprite$', '')
    New-Item -ItemType Directory -Force -Path (Split-Path $out) | Out-Null

    $png = "${out}_sheet.png"
    if ((Test-Path $png) -and ((Get-Item $png).LastWriteTime -gt $f.LastWriteTime)) { continue }

    & $Aseprite -b $f.FullName `
        --sheet $png --sheet-type packed `
        --data "${out}_sheet.json" --format json-array `
        --list-tags --list-slices --shape-padding 1 --trim
    Write-Host "OK $rel"
    $count++
}
Write-Host "Exportados: $count archivo(s)"
