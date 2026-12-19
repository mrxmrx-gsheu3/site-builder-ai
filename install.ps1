# PowerShell installer for Starlake site-builder-ai (Windows)
$ErrorActionPreference = "Stop"
$SkillName = "site-builder-ai"
$Src = Split-Path -Parent $MyInvocation.MyCommand.Path

foreach ($Dest in @(
  "$HOME\.claude\skills\$SkillName",
  "$HOME\.gemini\skills\$SkillName",
  "$HOME\.codex\skills\$SkillName"
)) {
  New-Item -ItemType Directory -Force -Path $Dest | Out-Null
  Copy-Item -Recurse -Force "$Src\*" $Dest
  Write-Host "[+] Installed $SkillName -> $Dest"
}
Write-Host "[+] Done! Start Starlake Studio: python scripts\site_studio.py"
