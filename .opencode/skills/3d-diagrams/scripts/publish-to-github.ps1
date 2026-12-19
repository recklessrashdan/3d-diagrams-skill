#!/usr/bin/env pwsh
#
# publish-to-github.ps1
#
# Part of the "3D Diagrams" skill — works on any AI agent / any OS with PowerShell.
#
# Creates a GitHub repository, pushes the listed diagram file(s), enables
# GitHub Pages, and prints the public URL(s).
#
# Usage:
#   .\scripts\publish-to-github.ps1 <repo-name> [diagram-file...]
#
# Prerequisites:
#   - git
#   - gh (GitHub CLI), authenticated:  gh auth login
#

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$RepoName,

    [Parameter(Mandatory = $false)]
    [string[]]$DiagramFiles = @(".")
)

# Prerequisite checks
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    Write-Error "error: 'gh' (GitHub CLI) is required"
    exit 1
}
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error "error: 'git' is required"
    exit 1
}

$auth = gh auth status 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Error "error: not authenticated with gh. Run: gh auth login"
    exit 1
}

Write-Host "Creating GitHub repository: $RepoName" -ForegroundColor Cyan
gh repo create $RepoName --public --source=. --remote=origin --confirm | Out-Null

Write-Host "Committing diagram files..." -ForegroundColor Cyan
git add $DiagramFiles
$status = git status --porcelain
if ($status) {
    git commit -m "Add 3D diagram files" | Out-Null
}

Write-Host "Pushing to GitHub..." -ForegroundColor Cyan
git branch -M main 2>$null | Out-Null
git push -u origin main | Out-Null

Write-Host "Enabling GitHub Pages..." -ForegroundColor Cyan
$pages = gh pages enable 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Warning "warning: could not auto-enable Pages. Enable it manually in repo Settings > Pages."
}

$user = (gh api user --jq '.login' 2>$null).Trim()
if (-not $user -or $user -eq "unknown") { $user = "<your-username>" }

$repoUrl = "https://github.com/$user/$RepoName"
$pagesUrl = "https://$user.github.io/$RepoName/"

Write-Host ""
Write-Host "=== Published ===" -ForegroundColor Green
Write-Host "Repository: $repoUrl"
Write-Host "Pages URL:  $pagesUrl"
