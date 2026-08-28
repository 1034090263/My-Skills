[CmdletBinding()]
param(
    [string]$Message,
    [switch]$NoPush
)

$ErrorActionPreference = 'Stop'

function Invoke-Git {
    param(
        [Parameter(Mandatory)]
        [string[]]$Arguments,
        [switch]$AllowFailure
    )

    & $script:GitExe @Arguments | ForEach-Object { Write-Host $_ }
    $exitCode = $LASTEXITCODE
    if (-not $AllowFailure -and $exitCode -ne 0) {
        throw "git $($Arguments -join ' ') failed with exit code $exitCode."
    }
    return $exitCode
}

function Get-UsableWindowsProxy {
    try {
        $settings = Get-ItemProperty -LiteralPath 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings'
        if ([int]$settings.ProxyEnable -ne 1 -or [string]::IsNullOrWhiteSpace($settings.ProxyServer)) {
            return $null
        }

        $proxyValue = [string]$settings.ProxyServer
        if ($proxyValue.Contains(';')) {
            $entries = @{}
            foreach ($part in $proxyValue.Split(';', [System.StringSplitOptions]::RemoveEmptyEntries)) {
                $pair = $part.Split('=', 2)
                if ($pair.Count -eq 2) {
                    $entries[$pair[0].Trim().ToLowerInvariant()] = $pair[1].Trim()
                }
            }
            if ($entries.ContainsKey('https')) {
                $proxyValue = $entries['https']
            } elseif ($entries.ContainsKey('http')) {
                $proxyValue = $entries['http']
            } else {
                return $null
            }
        } elseif ($proxyValue.Contains('=')) {
            $proxyValue = $proxyValue.Split('=', 2)[1]
        }

        if ($proxyValue -notmatch '^[a-z][a-z0-9+.-]*://') {
            $proxyValue = "http://$proxyValue"
        }

        $proxyUri = [Uri]$proxyValue
        $port = if ($proxyUri.IsDefaultPort) { 80 } else { $proxyUri.Port }
        $isListening = Test-NetConnection -ComputerName $proxyUri.Host -Port $port -InformationLevel Quiet -WarningAction SilentlyContinue
        if ($isListening) {
            return $proxyUri.AbsoluteUri.TrimEnd('/')
        }
    } catch {
        return $null
    }

    return $null
}

$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$sourceRoot = Join-Path $env:USERPROFILE '.codex\skills'
$destinationRoot = Join-Path $repoRoot 'skills'
$script:GitExe = (Get-Command git -ErrorAction Stop).Source
$robocopyExe = (Get-Command robocopy.exe -ErrorAction Stop).Source

if (-not (Test-Path -LiteralPath (Join-Path $repoRoot '.git'))) {
    throw "Repository metadata was not found at $repoRoot."
}
if (-not (Test-Path -LiteralPath $sourceRoot)) {
    throw "Codex skills directory was not found at $sourceRoot."
}

$personalSkills = @(
    Get-ChildItem -LiteralPath $sourceRoot -Directory -Force |
        Where-Object {
            -not $_.Name.StartsWith('.') -and
            (Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md'))
        } |
        Sort-Object Name
)

if ($personalSkills.Count -eq 0) {
    throw "No personal skills containing SKILL.md were found at $sourceRoot."
}

New-Item -ItemType Directory -Path $destinationRoot -Force | Out-Null

foreach ($skill in $personalSkills) {
    $target = Join-Path $destinationRoot $skill.Name
    New-Item -ItemType Directory -Path $target -Force | Out-Null
    & $robocopyExe $skill.FullName $target /MIR /XD '__pycache__' '.git' /XF '*.pyc' '*.pyo' '.DS_Store' 'Thumbs.db' /NFL /NDL /NJH /NJS /NP
    if ($LASTEXITCODE -ge 8) {
        throw "Failed to mirror skill '$($skill.Name)' (robocopy exit code $LASTEXITCODE)."
    }
    Write-Host "Synced $($skill.Name)"
}

Push-Location $repoRoot
try {
    Invoke-Git -Arguments @('add', '-A') | Out-Null

    $secretPattern = 'github_pat_[A-Za-z0-9_]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----'
    $secretMatches = @(& $script:GitExe grep --cached -n -I -E $secretPattern -- . 2>$null)
    if ($LASTEXITCODE -eq 0 -and $secretMatches.Count -gt 0) {
        Write-Host ($secretMatches -join [Environment]::NewLine)
        throw 'Potential credentials were found in staged files. Review the matches before committing.'
    }

    $diffExit = Invoke-Git -Arguments @('diff', '--cached', '--quiet') -AllowFailure
    if ($diffExit -eq 1) {
        if ([string]::IsNullOrWhiteSpace($Message)) {
            $Message = "Sync personal skills $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
        }
        Invoke-Git -Arguments @('commit', '-m', $Message) | Out-Null
        Write-Host "Committed: $Message"
    } elseif ($diffExit -eq 0) {
        Write-Host 'No local skill changes to commit.'
    } else {
        throw "Unable to inspect staged changes (git diff exit code $diffExit)."
    }

    if (-not $NoPush) {
        $proxy = Get-UsableWindowsProxy
        $pushExit = 1
        if ($proxy) {
            Write-Host "Pushing through Windows proxy $proxy"
            $pushExit = Invoke-Git -Arguments @('-c', "http.proxy=$proxy", 'push', '-u', 'origin', 'main') -AllowFailure
        }
        if ($pushExit -ne 0) {
            Write-Host 'Proxy push was unavailable; retrying with the direct connection.'
            Invoke-Git -Arguments @('push', '-u', 'origin', 'main') | Out-Null
        }
        Write-Host 'GitHub sync completed.'
    }
} finally {
    Pop-Location
}
