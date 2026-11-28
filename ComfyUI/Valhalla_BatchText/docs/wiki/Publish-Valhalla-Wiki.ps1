<# Synchronizes Batch Text to its production GitHub Wiki; removes the migrated camera pages. #>
[CmdletBinding()]
param(
    [string]$WorkDirectory = (Join-Path $env:TEMP 'Valhalla-BatchText-Wiki')
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..\..')).Path
$remote = 'https://github.com/darkvalley/Valhalla.wiki.git'
$sets = @(
    @{ Folder = 'docs/wiki'; Pages = @('Home.md','_Sidebar.md','About-Valhalla.md') },
    @{ Folder = 'ComfyUI/Valhalla_BatchText/docs/wiki'; Pages = @('Batch-Text.md','Automatic-and-Manual-Input-Labels.md','Reordering-Inputs.md','Using-TEXT-LIST.md','Combining-Inputs-and-Delimiters.md','Preview-and-Logging.md','Installation-and-Troubleshooting.md') }
)
$retired = @('Multi-Angle-Camera.md','Camera-Installation-and-Quick-Start.md','Camera-Controls.md','Camera-Batch-Angles.md','Camera-LoRA-Profiles.md','Camera-Workflow-Examples.md','Camera-Troubleshooting.md')
$pages = @()
foreach ($set in $sets) {
    foreach ($page in $set.Pages) {
        $file = Join-Path (Join-Path $root $set.Folder) $page
        if (-not (Test-Path -LiteralPath $file)) { throw "Missing Wiki source: $file" }
        $pages += $page
    }
}
if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw 'Git for Windows is required.' }
if (Test-Path -LiteralPath (Join-Path $WorkDirectory '.git')) {
    $origin = & git -C $WorkDirectory remote get-url origin
    if ($LASTEXITCODE -ne 0 -or $origin -ne $remote) { throw 'Unexpected Wiki remote.' }
    $status = & git -C $WorkDirectory status --porcelain
    if ($LASTEXITCODE -ne 0 -or $status) { throw 'Wiki checkout has uncommitted changes; resolve them first.' }
    & git -C $WorkDirectory pull --ff-only
    if ($LASTEXITCODE -ne 0) { throw 'Unable to update Wiki checkout.' }
} else {
    if (Test-Path -LiteralPath $WorkDirectory) { throw "Directory is not a Git repository: $WorkDirectory" }
    & git clone $remote $WorkDirectory
    if ($LASTEXITCODE -ne 0) { throw 'Cannot clone Wiki; check permissions and Wiki initialization.' }
}
foreach ($set in $sets) {
    foreach ($page in $set.Pages) {
        Copy-Item -LiteralPath (Join-Path (Join-Path $root $set.Folder) $page) -Destination (Join-Path $WorkDirectory $page) -Force
    }
}
& git -C $WorkDirectory rm --ignore-unmatch -- $retired
if ($LASTEXITCODE -ne 0) { throw 'Removing migrated Wiki pages failed' }
& git -C $WorkDirectory add -- $pages
if ($LASTEXITCODE -ne 0) { throw 'git add failed' }
& git -C $WorkDirectory diff --cached --quiet
if ($LASTEXITCODE -eq 0) { Write-Host 'Wiki is up to date.'; exit 0 }
if ($LASTEXITCODE -ne 1) { throw 'git diff failed' }
& git -C $WorkDirectory commit -m 'Publish Batch Text-only Wiki'
if ($LASTEXITCODE -ne 0) { throw 'git commit failed; check user name and email.' }
& git -C $WorkDirectory push origin HEAD
if ($LASTEXITCODE -ne 0) { throw 'git push failed; check permissions or concurrent changes.' }
Write-Host 'Published https://github.com/darkvalley/Valhalla/wiki'
