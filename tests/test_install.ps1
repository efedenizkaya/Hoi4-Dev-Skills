# Smoke test for install.ps1 — mirrors tests/test_install.sh.
# Invoked by pytest (tests/test_install_ps.py) and the Windows CI leg.
$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot

# Discover every skill directory in the bundle dynamically
$skills = @(Get-ChildItem -Path (Join-Path $repo "skills") -Directory | Sort-Object Name | ForEach-Object { $_.Name })
if ($skills.Count -eq 0) { throw "no skill directories found under skills/" }

$tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("hoi4-install-" + [guid]::NewGuid())
try {
    & (Join-Path $repo "install.ps1") -Agent claude -HomeDir $tmp | Out-Null
    # bundle: every skills/* directory installs, not just hoi4-modding
    foreach ($s in $skills) {
        if (-not (Test-Path (Join-Path $tmp ".claude\skills\$s\SKILL.md"))) { throw "claude install missing $s SKILL.md" }
        if (-not (Test-Path (Join-Path $tmp ".claude\skills\$s\.hoi4-installer.json"))) { throw "manifest missing for $s" }
    }
    if (-not (Test-Path (Join-Path $tmp ".claude\skills\hoi4-modding\references\events.md"))) { throw "claude install missing reference" }
    if (-not (Test-Path (Join-Path $tmp ".claude\skills\hoi4-planning\references\plan-template.md"))) { throw "claude install missing planning reference" }

    # manifest stamps bundle version and gameVersion when metadata.json is present
    if (Test-Path (Join-Path $repo "metadata.json")) {
        $manifest = Get-Content -Raw (Join-Path $tmp ".claude\skills\hoi4-modding\.hoi4-installer.json") | ConvertFrom-Json
        if (-not $manifest.version) { throw "manifest missing version" }
        if (-not $manifest.gameVersion) { throw "manifest missing gameVersion" }
    }

    & (Join-Path $repo "install.ps1") -Dest (Join-Path $tmp "anywhere") | Out-Null
    foreach ($s in $skills) {
        if (-not (Test-Path (Join-Path $tmp "anywhere\$s\SKILL.md"))) { throw "dest install missing $s SKILL.md" }
    }

    $out = & (Join-Path $repo "install.ps1") -Agent claude -HomeDir $tmp
    if (-not ($out -match "already installed")) { throw "second run not idempotent" }

    # -Mode list is deterministic and filters when -Agent is given
    $listAll = & (Join-Path $repo "install.ps1") -Mode list -HomeDir $tmp
    $agentOrder = ($listAll | ForEach-Object { ($_ -split "\s+")[0] } | Select-Object -Unique) -join ","
    if ($agentOrder -ne "claude,zcode,codex,cursor,gemini,opencode,copilot") { throw "list order not deterministic: $agentOrder" }
    $listClaude = & (Join-Path $repo "install.ps1") -Mode list -Agent claude -HomeDir $tmp
    if (-not ($listClaude -match "^claude\s+.*\s+installed$")) { throw "claude not reported as installed in list" }
    if ($listClaude -match "^gemini\s+") { throw "list -Agent claude leaked gemini" }

    # unknown -Agent exits 2 on list and uninstall
    $procList = Start-Process -FilePath "powershell" -ArgumentList @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", (Join-Path $repo "install.ps1"), "-Mode", "list", "-Agent", "nonexistent", "-HomeDir", $tmp) -Wait -PassThru -NoNewWindow
    if ($procList.ExitCode -ne 2) { throw "unknown agent on list returned $($procList.ExitCode)" }
    $procUninst = Start-Process -FilePath "powershell" -ArgumentList @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", (Join-Path $repo "install.ps1"), "-Mode", "uninstall", "-Agent", "nonexistent", "-HomeDir", $tmp) -Wait -PassThru -NoNewWindow
    if ($procUninst.ExitCode -ne 2) { throw "unknown agent on uninstall returned $($procUninst.ExitCode)" }

    # scoped uninstall: gemini survives claude uninstall
    & (Join-Path $repo "install.ps1") -Agent gemini -HomeDir $tmp | Out-Null
    & (Join-Path $repo "install.ps1") -Mode uninstall -Agent claude -HomeDir $tmp | Out-Null
    foreach ($s in $skills) {
        if (Test-Path (Join-Path $tmp ".claude\skills\$s")) { throw "claude $s not removed" }
        if (-not (Test-Path (Join-Path $tmp ".gemini\skills\$s\SKILL.md"))) { throw "gemini $s wrongly removed" }
    }

    # foreign dir protected and flagged in -Mode list
    New-Item -ItemType Directory -Force -Path (Join-Path $tmp ".cursor\skills\hoi4-modding") | Out-Null
    Set-Content -Path (Join-Path $tmp ".cursor\skills\hoi4-modding\user_file.txt") -Value "USER"
    $listCursor = & (Join-Path $repo "install.ps1") -Mode list -Agent cursor -HomeDir $tmp
    if (-not ($listCursor -match "installed \(foreign\)")) { throw "foreign dir not flagged in -Mode list" }
    & (Join-Path $repo "install.ps1") -Mode uninstall -Agent cursor -HomeDir $tmp | Out-Null
    if (-not (Test-Path (Join-Path $tmp ".cursor\skills\hoi4-modding\user_file.txt"))) { throw "foreign dir wiped" }

    # dry-run does not install
    & (Join-Path $repo "install.ps1") -Mode dry-run -Agent codex -HomeDir $tmp | Out-Null
    foreach ($s in $skills) {
        if (Test-Path (Join-Path $tmp ".codex\skills\$s")) { throw "dry-run installed $s" }
    }

    Write-Host "install.ps1 smoke test OK"
} finally {
    Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
}
