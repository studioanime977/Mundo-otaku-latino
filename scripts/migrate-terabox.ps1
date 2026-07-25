# 🔄 Script de Migración TeraBox
# Actualiza automáticamente los archivos de episodios para incluir soporte TeraBox
# Mundo Otaku Latino - 2026

param(
    [string]$AnimePath = ".\public\anime",
    [switch]$DryRun,
    [switch]$Verbose
)

# Colores para output
$Green = "`e[32m"
$Yellow = "`e[33m"
$Red = "`e[31m"
$Cyan = "`e[36m"
$Reset = "`e[0m"

Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
Write-Host "${Cyan}  🔄 MIGRACIÓN TERA BOX - Mundo Otaku Latino${Reset}"
Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
Write-Host ""

# Verificar que existe la carpeta de anime
if (-not (Test-Path $AnimePath)) {
    Write-Host "${Red}❌ No se encontró la carpeta: $AnimePath${Reset}"
    exit 1
}

# Obtener todos los archivos HTML de temporada/episodios
$seasonFiles = Get-ChildItem -Path $AnimePath -Recurse -Filter "*.html" | 
    Where-Object { $_.Name -match "(season|temporada|classic|episodio)" -and $_.Name -notmatch "(descargar|pelicula|movie)" }

Write-Host "${Green}📁 Archivos encontrados: $($seasonFiles.Count)${Reset}"
Write-Host ""

# Contadores
$updated = 0
$skipped = 0
$errors = 0

foreach ($file in $seasonFiles) {
    $relativePath = $file.FullName.Replace((Get-Location).Path, "").TrimStart("\")
    
    if ($Verbose) {
        Write-Host "${Cyan}📄 Procesando: $relativePath${Reset}"
    }
    
    # Leer contenido del archivo
    $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8
    
    # Verificar si ya tiene TeraBox
    if ($content -match 'data-server="TeraBox"') {
        if ($Verbose) {
            Write-Host "${Yellow}  ⏭️  Ya tiene TeraBox integrado${Reset}"
        }
        $skipped++
        continue
    }
    
    # Verificar si tiene el patrón de servidores (server-card)
    if ($content -notmatch 'data-server="MixDrop|data-server="StreamTape|server-card') {
        if ($Verbose) {
            Write-Host "${Yellow}  ⚠️  No tiene selector de servidores estándar${Reset}"
        }
        $skipped++
        continue
    }
    
    # Verificar si tiene el array de episodios
    if ($content -notmatch "const episodes\s*=\s*\[") {
        if ($Verbose) {
            Write-Host "${Yellow}  ⚠️  No tiene array de episodios detectable${Reset}"
        }
        $skipped++
        continue
    }
    
    if ($DryRun) {
        Write-Host "${Green}  ✅ Se actualizaría: $relativePath${Reset}"
        $updated++
        continue
    }
    
    # Crear backup
    $backupPath = "$($file.FullName).bak"
    Copy-Item -Path $file.FullName -Destination $backupPath -Force
    
    try {
        # 1. Agregar script de TeraBox si no existe
        if ($content -notmatch 'terabox-player\.js') {
            $scriptTag = '  <script src="../../assets/js/terabox-player.js"></script>'
            $content = $content -replace '(</body>)', "$scriptTag`n`$1"
        }
        
        # 2. Agregar botón de TeraBox después del último server-card
        $teraboxButton = @'

              <!-- TeraBox -->
              <a href="#" class="server-card" data-server="TeraBox" data-url-lat="#" data-url-sub="#" aria-label="TeraBox">
                <img src="../../../ico/terabox.png" alt="TeraBox">
                <span>TeraBox</span>
              </a>
'@
        
        # Encontrar el último server-card y agregar después
        $content = $content -replace '(<a[^>]*class="server-card"[^>]*>.*?</a>)\s*(</div>)\s*(<div class="player-frame-wrap")', "`$1`n$teraboxButton`n`$2`n`$3"
        
        # 3. Agregar propiedad 'tera' a los episodios
        # Buscar patrón de objetos de episodio y agregar tera si no existe
        $content = $content -replace '(\{[^{}]*num:\s*\d+[^{}]*title:\s*"[^"]*"[^{}]*op[12]:\s*"[^"]*")(\s*\})', "`$1, tera: ""`$2"
        
        # 4. Actualizar función applyEpisodeToServerGrid para incluir TeraBox
        $teraboxFunction = @'
    const teraboxCard = document.querySelector('.server-card[data-server="TeraBox"]');
    if (teraboxCard) {
      teraboxCard.setAttribute('data-url-lat', ep.tera || '#');
      teraboxCard.setAttribute('data-url-sub', '#');
    }
'@
        
        if ($content -match 'function applyEpisodeToServerGrid\(ep\)') {
            # Agregar después de la línea de streamtapeCard
            $content = $content -replace "(streamtapeCard\.setAttribute\('data-url-sub', '#'\);)", "`$1`n$teraboxFunction"
        }
        
        # Guardar cambios
        Set-Content -Path $file.FullName -Value $content -Encoding UTF8 -NoNewline
        
        Write-Host "${Green}  ✅ Actualizado: $relativePath${Reset}"
        $updated++
        
    } catch {
        Write-Host "${Red}  ❌ Error en: $relativePath - $($_.Exception.Message)${Reset}"
        
        # Restaurar backup
        if (Test-Path $backupPath) {
            Copy-Item -Path $backupPath -Destination $file.FullName -Force
            Remove-Item -Path $backupPath -Force
        }
        $errors++
    }
}

# Resumen
Write-Host ""
Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
Write-Host "${Cyan}  📊 RESUMEN DE MIGRACIÓN${Reset}"
Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
Write-Host ""
Write-Host "${Green}  ✅ Archivos actualizados: $updated${Reset}"
Write-Host "${Yellow}  ⏭️  Archivos omitidos: $skipped${Reset}"
Write-Host "${Red}  ❌ Errores: $errors${Reset}"
Write-Host ""

if ($DryRun) {
    Write-Host "${Yellow}  ℹ️  Modo DRY RUN - No se realizaron cambios reales${Reset}"
    Write-Host "${Yellow}  Ejecuta sin -DryRun para aplicar los cambios${Reset}"
}

if ($updated -gt 0 -and -not $DryRun) {
    Write-Host "${Green}  💡 Se crearon backups con extensión .bak${Reset}"
    Write-Host "${Green}  Puedes eliminarlos con: Remove-Item -Path '*.bak' -Recurse${Reset}"
}

Write-Host ""
Write-Host "${Cyan}═══════════════════════════════════════════════════════════════${Reset}"
