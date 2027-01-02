# Install every skill in this bundle (every directory under skills/) into
# AI agent skill directories (Windows).
# One stored copy (this repo) is copied out to each agent; re-run to update.
#
# Usage:
#   powershell -ExecutionPolicy Bypass -File install.ps1              # all detected agents
#   powershell -ExecutionPolicy Bypass -File install.ps1 -Agent claude
#   powershell -ExecutionPolicy Bypass -File install.ps1 -Dest C:\some\dir
[CmdletBinding()]
param(
    [string]$Agent = "",
    [string]$Dest = "",
    [string]$HomeDir = $env:USERPROFILE,
    [ValidateSet("install", "dry-run", "update", "uninstall", "list")]
    [string]$Mode = "install",
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path

# Every directory under skills/ is one skill in the bundle; adding a
# skill there is enough — the installers pick it up automatically.
# Check the directory exists first: with $ErrorActionPreference = "Stop"
# Get-ChildItem on a missing skills/ would throw before the exit-2
# guard below could run (install.sh has the same guard).
$skillsPath = Join-Path $root "skills"
if (-not (Test-Path $skillsPath)) {
    [Console]::Error.WriteLine("error: no skill directories found under skills/")
    exit 2
}
$skillDirs = @(Get-ChildItem -Path $skillsPath -Directory | Sort-Object Name)
if ($skillDirs.Count -eq 0) {
    [Console]::Error.WriteLine("error: no skill directories found under skills/")
    exit 2
}

$agents = [ordered]@{
    claude    = ".claude\skills"
    zcode     = ".agents\skills"
    codex     = ".codex\skills"
    cursor    = ".cursor\skills"
    gemini    = ".gemini\skills"
    opencode  = ".config\opencode\skills"
    copilot   = ".copilot\skills"
}

$MANIFEST_NAME = ".hoi4-installer.json"

$bundleVersion = ""
$gameVersion = ""
$metaPath = Join-Path $root "metadata.json"
if (Test-Path $metaPath) {
    try {
        $meta = Get-Content -Raw -Path $metaPath -Encoding UTF8 | ConvertFrom-Json
        if ($meta.version) { $bundleVersion = [string]$meta.version }
        if ($meta.gameVersion) { $gameVersion = [string]$meta.gameVersion }
    } catch {
        # Leave metadata stamps empty if metadata.json cannot be parsed
    }
}

function Assert-KnownAgent {
    if ($Agent -ne "" -and -not $agents.Contains($Agent)) {
        [Console]::Error.WriteLine("error: unknown agent '$Agent' (known: $($agents.Keys -join ', '))")
        exit 2
    }
}

function Assert-NoReparsePoint {
    param([string]$Src)
    # No shipped skill needs a symlink/junction: refuse a reparse-point
    # skill root or any reparse point inside the source tree before
    # copying, so Copy-Item can never pull outside contents into the
    # installed skill. Walk manually without descending into links.
    $reparse = [System.IO.FileAttributes]::ReparsePoint
    $rootItem = Get-Item -Force $Src
    if ($rootItem.Attributes -band $reparse) {
        throw "refusing to install symlinked skill directory: $Src"
    }
    $stack = New-Object System.Collections.Generic.Stack[string]
    $stack.Push($Src)
    while ($stack.Count -gt 0) {
        $cur = $stack.Pop()
        foreach ($entry in [System.IO.Directory]::GetFileSystemEntries($cur)) {
            if ([System.IO.File]::GetAttributes($entry) -band $reparse) {
                throw "refusing to install ${Src}: contains reparse point $entry"
            }
            if ([System.IO.Directory]::Exists($entry)) {
                $stack.Push($entry)
            }
        }
    }
}

function Test-InstallerOwned {
    param([string]$Target)
    Test-Path (Join-Path $Target $MANIFEST_NAME)
}

function Install-One {
    param([string]$TargetDir, [System.IO.DirectoryInfo]$SkillDir)
    $skillName = $SkillDir.Name
    $skillSrc = $SkillDir.FullName
    Assert-NoReparsePoint $skillSrc
    $target = Join-Path $TargetDir $skillName
    if ((Test-Path $target) -and -not (Test-InstallerOwned $target)) {
        if ($Force) {
            Write-Output "force: replacing foreign dir $target"
        } else {
            Write-Output "skip: $target exists and is NOT installer-managed (use -Force to replace)"
            return
        }
    }
    if ($Mode -eq "dry-run") {
        if (Test-Path $target) { Write-Output "would update: $target" }
        else { Write-Output "would install: $target" }
        return
    }
    if ($Mode -eq "update" -and -not (Test-Path $target)) { return }
    if (Test-Path $target) {
        Write-Output "already installed: $target (updating)"
        Remove-Item -Recurse -Force $target
    }
    New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
    Copy-Item -Recurse -Force $skillSrc $target
    $manifest = [ordered]@{
        tool         = "hoi4-dev-skills installer"
        installed_at = [DateTime]::UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ")
    }
    if ($bundleVersion -ne "") { $manifest["version"] = $bundleVersion }
    if ($gameVersion -ne "") { $manifest["gameVersion"] = $gameVersion }
    Set-Content -Path (Join-Path $target $MANIFEST_NAME) `
        -Value ($manifest | ConvertTo-Json -Compress) -Encoding UTF8
    Write-Output "installed: $target"
}

function Install-To {
    param([string]$TargetDir)
    foreach ($skillDir in $skillDirs) {
        Install-One $TargetDir $skillDir
    }
}

function List-Agents {
    param([string]$Base)
    foreach ($entry in $agents.GetEnumerator()) {
        if ($Agent -ne "" -and $entry.Key -ne $Agent) { continue }
        foreach ($skillDir in $skillDirs) {
            $skillName = $skillDir.Name
            $target = Join-Path $Base "$($entry.Value)\$skillName"
            if (Test-Path $target) {
                $state = if (Test-InstallerOwned $target) { "installed" } else { "installed (foreign)" }
            } else {
                $state = "not installed"
            }
            Write-Output ("{0,-10} {1,-30} {2}" -f $entry.Key, $target, $state)
        }
    }
}

function Uninstall-All {
    param([string]$Base)
    $removed = 0
    foreach ($entry in $agents.GetEnumerator()) {
        if ($Agent -ne "" -and $entry.Key -ne $Agent) { continue }
        foreach ($skillDir in $skillDirs) {
            $skillName = $skillDir.Name
            $target = Join-Path $Base "$($entry.Value)\$skillName"
            if (Test-Path $target) {
                if (Test-InstallerOwned $target) {
                    Remove-Item -Recurse -Force $target
                    Write-Output "removed: $target"
                    $removed = 1
                } elseif ($Force) {
                    Remove-Item -Recurse -Force $target
                    Write-Output "force-removed foreign dir: $target"
                    $removed = 1
                } else {
                    Write-Output "skip: $target is not installer-managed (use -Force to remove)"
                }
            }
        }
    }
    if ($removed -eq 0) { Write-Output "nothing to uninstall under $Base" }
}

Assert-KnownAgent

if ($Mode -eq "list") {
    List-Agents $HomeDir
    exit 0
}
if ($Mode -eq "uninstall") {
    Uninstall-All $HomeDir
    exit 0
}

if ($Dest -ne "") {
    Install-To $Dest
    exit 0
}

$found = 0
foreach ($entry in $agents.GetEnumerator()) {
    if ($Agent -ne "" -and $entry.Key -ne $Agent) { continue }
    $topDir = $entry.Value.Split("\")[0]
    $base = Join-Path $HomeDir $topDir
    if ((Test-Path $base) -or ($Agent -eq $entry.Key)) {
        Install-To (Join-Path $HomeDir $entry.Value)
        $found = 1
    }
}

if ($found -eq 0) {
    Write-Output "no supported agent directories found under $HomeDir."
    Write-Output "install manually with -Dest, or name an agent: $($agents.Keys -join ', ')"
    exit 1
}
