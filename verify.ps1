param([string]$Python)

$ErrorActionPreference = 'Stop'
$server = $null
Push-Location -LiteralPath $PSScriptRoot
try {
    if (-not $Python) {
        $venvPython = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
        $Python = if (Test-Path -LiteralPath $venvPython) { $venvPython } else { 'python' }
    }
    Write-Host "PowerShell $($PSVersionTable.PSVersion)"
    & $Python -E --version
    & $Python -E -B -m pytest -p no:cacheprovider -q
    if ($LASTEXITCODE -ne 0) { throw "pytest exited with code $LASTEXITCODE" }

    # Use the base interpreter so the Windows venv launcher cannot leave a child behind.
    $basePython = & $Python -E -c 'import sys; print(sys._base_executable)'
    if ($LASTEXITCODE -ne 0) { throw 'Could not locate the base Python interpreter' }
    $start = New-Object System.Diagnostics.ProcessStartInfo
    $start.FileName = $basePython
    $start.Arguments = '-E -B -m jobfeed.server --port 0'
    $start.WorkingDirectory = $PSScriptRoot
    $start.UseShellExecute = $false
    $start.RedirectStandardOutput = $true
    $start.RedirectStandardError = $true
    $server = [System.Diagnostics.Process]::Start($start)
    $stderr = $server.StandardError.ReadToEndAsync()
    $ready = $server.StandardOutput.ReadLineAsync()
    if (-not $ready.Wait(5000)) { throw 'Server startup timed out' }
    if ($ready.Result -notmatch '^Listening on (http://127\.0\.0\.1:[0-9]+)$') {
        throw "Unexpected server startup response: $($ready.Result)"
    }
    Write-Host "Server PID $($server.Id): $($ready.Result)"
    & $Python -E -B (Join-Path $PSScriptRoot 'tests\http_check.py') $Matches[1]
    if ($LASTEXITCODE -ne 0) { throw "HTTP verification exited with code $LASTEXITCODE" }
} catch {
    if ($server -and $server.HasExited -and $stderr -and $stderr.Wait(1000)) {
        Write-Host $stderr.Result
    }
    throw
} finally {
    try {
        if ($server) {
            if (-not $server.HasExited) { $server.Kill() }
            if (-not $server.WaitForExit(5000)) { throw 'Server did not stop' }
            Write-Host "Server PID $($server.Id) stopped"
            $server.Dispose()
        }
    } finally {
        Pop-Location
    }
}