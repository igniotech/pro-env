
$ErrorActionPreference = "Stop"

$Repository = "igniotech/pro-env"
$Branch = "main"
$TempDir = Join-Path $env:TEMP ("pro-env-" + [guid]::NewGuid().ToString())

try {
    Write-Host "Downloading Pro Env..."

    New-Item -ItemType Directory -Path $TempDir -Force | Out-Null

    $ZipUrl = "https://codeload.github.com/$Repository/zip/refs/heads/$Branch"
    $ZipFile = Join-Path $TempDir "pro-env.zip"

    Invoke-WebRequest -Uri $ZipUrl -OutFile $ZipFile -UseBasicParsing

    Expand-Archive -Path $ZipFile -DestinationPath $TempDir -Force

    $SourceDir = Join-Path $TempDir "pro-env-$Branch"
    $Initializer = Join-Path $SourceDir "project_environment_template_initializer.py"

    if (!(Test-Path $Initializer) -or !(Test-Path (Join-Path $SourceDir "templates"))) {
        throw "The downloaded archive is missing required project files."
    }

    # Find a compatible Python installation.
    $PythonExe = $null
    $PythonArgs = @()

    $Candidates = @(
        @{ Name = "py"; Args = @("-3") },
        @{ Name = "python"; Args = @() },
        @{ Name = "python3"; Args = @() }
    )

    foreach ($Candidate in $Candidates) {
        $Command = Get-Command $Candidate.Name -ErrorAction SilentlyContinue

        if (!$Command) {
            continue
        }

        $PrefixArgs = $Candidate.Args
        $VersionOutput = & $Command.Source @PrefixArgs --version 2>&1

        if ("$VersionOutput" -match "Python (\d+)\.(\d+)") {
            $Major = [int]$Matches[1]
            $Minor = [int]$Matches[2]

            if ($Major -gt 3 -or ($Major -eq 3 -and $Minor -ge 10)) {
                $PythonExe = $Command.Source
                $PythonArgs = $PrefixArgs
                break
            }
        }
    }

    if (!$PythonExe) {
        throw "Python 3.10 or newer was not found. Install Python and try again."
    }

    Write-Host "Starting Pro Env initializer..."

    & $PythonExe @PythonArgs $Initializer

    if ($LASTEXITCODE -ne 0) {
        throw "The initializer exited with an error (code $LASTEXITCODE)."
    }
}
finally {
    if (Test-Path $TempDir) {
        Remove-Item $TempDir -Recurse -Force
    }
}
