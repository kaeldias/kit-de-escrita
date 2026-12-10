$ErrorActionPreference = "Stop"
$root = $PSScriptRoot

function Find-Python {
    $launcher = Get-Command py.exe -ErrorAction SilentlyContinue
    if ($launcher) {
        & $launcher.Source -3 -c "import sys; assert sys.version_info >= (3, 10)" 2>$null
        if ($LASTEXITCODE -eq 0) {
            return @{ Command = $launcher.Source; Arguments = @("-3") }
        }
    }

    $python = Get-Command python.exe -ErrorAction SilentlyContinue
    if ($python) {
        & $python.Source -c "import sys; assert sys.version_info >= (3, 10)" 2>$null
        if ($LASTEXITCODE -eq 0) {
            return @{ Command = $python.Source; Arguments = @() }
        }
    }

    return $null
}

$python = Find-Python
if (-not $python) {
    $winget = Get-Command winget.exe -ErrorAction SilentlyContinue
    if (-not $winget) {
        throw "Python 3.10+ is required. Install it from https://www.python.org/downloads/ and run this script again."
    }

    Write-Host "Installing Python 3.12 for the current user with winget..."
    & $winget.Source install --id Python.Python.3.12 --exact --scope user --silent --accept-package-agreements --accept-source-agreements
    if ($LASTEXITCODE -ne 0) {
        throw "Python installation failed. Install Python 3.10+ and run this script again."
    }

    $userPath = [Environment]::GetEnvironmentVariable("PATH", "User")
    $env:PATH = "$env:PATH;$userPath"
    $python = Find-Python
    if (-not $python) {
        throw "Python was installed but this shell cannot find it. Open a new PowerShell window and run the script again."
    }
}

$installer = Join-Path $root "tools/install_skills.py"
& $python.Command @($python.Arguments) $installer
if ($LASTEXITCODE -ne 0) {
    throw "Skill installation failed with exit code $LASTEXITCODE."
}

$starter = Join-Path $root "tools/start_project.py"
& $python.Command @($python.Arguments) $starter
if ($LASTEXITCODE -ne 0) {
    throw "Starter project preparation failed with exit code $LASTEXITCODE."
}

$estimator = Join-Path $root "ferramentas/estimar_duracao.py"
$example = Join-Path $root "examples/speech.txt"
& $python.Command @($python.Arguments) $estimator $example
if ($LASTEXITCODE -ne 0) {
    throw "The duration example failed with exit code $LASTEXITCODE."
}
Write-Host "Installation and duration example completed."
