# Mesmo instalador de install.ps1, com o nome usado no kit de edição.
# Same installer as install.ps1, under the name used by the video editing kit.
& (Join-Path $PSScriptRoot "install.ps1") @args
exit $LASTEXITCODE
