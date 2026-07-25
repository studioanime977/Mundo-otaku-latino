# 🔍 Script de Verificación TeraBox
# Verifica que todos los archivos tengan TeraBox correctamente integrado
# Mundo Otaku Latino - 2026

param(
    [string]$AnimePath = ".\public\anime",
    [switch]$Fix
)

# Colores para output
$Green = "`e[32m"
$Yellow = "`e[33m"
$Red = "`e[31m"
$Cyan = "`e[36m"
$Reset = "`e[0m"

Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
Write-Host "${Cyan}  🔍 VERIFICACIÓN TERA BOX - Mundo Otaku Latino${Reset}"
Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
Write-Host ""

# Obtener todos los archivos HTML de temporada/episodios
$seasonFiles = Get-ChildItem -Path $AnimePath -Recurse -Filter "*.html" | 
    Where-Object { $_.Name -match "(season|temporada|classic|episodio)" -and $_.Name -notmatch "(descargar|pelicula|movie)" }

Write-Host "${Green}📁 Archivos encontrados: $($seasonFiles.Count)${Reset}"
Write-Host ""

# Contadores
$withTeraBox = 0
$withoutTeraBox = 0
$issues = @()

foreach ($file in $seasonFiles) {
    $relativePath = $file.FullName.Replace((Get-Location).Path, "").TrimStart("\")
    $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8
    
    $hasIssues = @()
    
    # Verificar 1: Tiene script de TeraBox
    if ($content -match 'terabox-player\.js') {
        # OK
    } else {
        $hasIssues += "Falta script terabox-player.js"
    }
    
    # Verificar 2: Tiene botón de TeraBox
    if ($content -match 'data-server="TeraBox"') {
        # OK
    } else {
        $hasIssues += "Falta botón TeraBox en server-grid"
    }
    
    # Verificar 3: Tiene propiedad 'tera' en episodios
    if ($content -match 'tera:') {
        # OK
    } else {
        $hasIssues += "Falta propiedad 'tera' en episodios"
    }
    
    # Verificar 4: Tiene applyEpisodeToServerGrid para TeraBox
    if ($content -match 'server-card\[data-server="TeraBox"\]') {
        # OK
    } else {
        $hasIssues += "Falta applyEpisodeToServerGrid para TeraBox"
    }
    
    if ($hasIssues.Count -eq 0) {
        $withTeraBox++
        Write-Host "${Green}✅ $relativePath${Reset}"
    } else {
        $withoutTeraBox++
        Write-Host "${Red}❌ $relativePath${Reset}"
        foreach ($issue in $hasIssues) {
            Write-Host "${Yellow}   - $issue${Reset}"
        }
        $issues += @{
            File = $file.FullName
            RelativePath = $relativePath
            Issues = $hasIssues
        }
    }
}

# Resumen
Write-Host ""
Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
Write-Host "${Cyan}  📊 RESUMEN DE VERIFICACIÓN${Reset}"
Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
Write-Host ""
Write-Host "${Green}  ✅ Archivos correctos: $withTeraBox${Reset}"
Write-Host "${Red}  ❌ Archivos con problemas: $withoutTeraBox${Reset}"
Write-Host ""

if ($issues.Count -gt 0) {
    Write-Host "${Yellow}  📋 Archivos que necesitan atención:${Reset}"
    foreach ($issue in $issues) {
        Write-Host "${Yellow}     - $($issue.RelativePath)${Reset}"
    }
    Write-Host ""
    
    if ($Fix) {
        Write-Host "${Cyan}  🔧 Ejecutando script de migración...${Reset}"
        & ".\scripts\migrate-terabox.ps1" -AnimePath $AnimePath
    } else {
        Write-Host "${Cyan}  💡 Ejecuta con -Fix para corregir automáticamente:${Reset}"
        Write-Host "${Cyan}     .\scripts\verify-terabox.ps1 -Fix${Reset}"
    }
}

Write-Host ""
Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
