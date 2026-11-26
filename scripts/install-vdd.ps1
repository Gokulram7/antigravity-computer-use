<#
.SYNOPSIS
    Installs VirtualDrivers/Virtual-Display-Driver (MttVDD) on Windows 10/11
    and configures a dedicated virtual display for Antigravity Computer Use.
.DESCRIPTION
    Must be run from an Elevated (Administrator) PowerShell session.
    Downloads the official community silent installer or driver release from
    https://github.com/VirtualDrivers/Virtual-Display-Driver, installs the
    driver, and writes C:\VirtualDisplayDriver\vdd_settings.xml.
#>
[CmdletBinding()]
param(
    [int]$MonitorCount = 1,
    [int]$Width = 1920,
    [int]$Height = 1080,
    [int]$RefreshRate = 60
)

$ErrorActionPreference = "Stop"

# Verify Administrator privileges
$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator
)
if (-not $isAdmin) {
    Write-Error "Administrator privileges are required to install the Virtual Display Driver. Run scripts\install-vdd-admin.cmd or open PowerShell as Administrator."
    exit 1
}

Write-Host "=== Antigravity Virtual Display Driver Installer ===" -ForegroundColor Cyan

# Check if already installed
$existing = Get-PnpDevice -Class Display -ErrorAction SilentlyContinue | Where-Object {
    $_.FriendlyName -match 'Virtual|MttVDD|Idd' -or $_.InstanceId -match 'MttVDD|IDD'
}
if ($existing) {
    Write-Host "Virtual Display Driver already detected:" -ForegroundColor Green
    $existing | Format-Table FriendlyName, Status, InstanceId -AutoSize
} else {
    $workDir = Join-Path $env:TEMP "agy-vdd-install"
    New-Item -ItemType Directory -Force -Path $workDir | Out-Null

    Write-Host "Fetching official silent-install.ps1 from VirtualDrivers/Virtual-Display-Driver..." -ForegroundColor Yellow
    $silentUrl = "https://raw.githubusercontent.com/VirtualDrivers/Virtual-Display-Driver/master/Community%20Scripts/silent-install.ps1"
    $localScript = Join-Path $workDir "silent-install.ps1"

    try {
        Invoke-WebRequest -Uri $silentUrl -OutFile $localScript -UseBasicParsing
        Write-Host "Running official silent-install.ps1..." -ForegroundColor Yellow
        & powershell -NoProfile -ExecutionPolicy Bypass -File $localScript
    } catch {
        Write-Warning "Community silent-install.ps1 failed ($($_.Exception.Message))."
        Write-Host "Opening GitHub Releases page for manual download: https://github.com/VirtualDrivers/Virtual-Display-Driver/releases/latest" -ForegroundColor Yellow
        Start-Process "https://github.com/VirtualDrivers/Virtual-Display-Driver/releases/latest"
        exit 2
    }
}

# Write C:\VirtualDisplayDriver\vdd_settings.xml
$vddDir = "C:\VirtualDisplayDriver"
New-Item -ItemType Directory -Force -Path $vddDir | Out-Null
$xmlPath = Join-Path $vddDir "vdd_settings.xml"

$xmlContent = @"
<?xml version="1.0" encoding="utf-8"?>
<vdd_settings>
  <monitors>
    <count>$MonitorCount</count>
  </monitors>
  <resolutions>
    <resolution>
      <width>$Width</width>
      <height>$Height</height>
      <refresh_rate>$RefreshRate</refresh_rate>
    </resolution>
    <resolution>
      <width>1280</width>
      <height>720</height>
      <refresh_rate>60</refresh_rate>
    </resolution>
    <resolution>
      <width>1600</width>
      <height>900</height>
      <refresh_rate>60</refresh_rate>
    </resolution>
  </resolutions>
  <options>
    <CustomEdid>false</CustomEdid>
    <PreventSpoof>true</PreventSpoof>
    <SDR10bit>false</SDR10bit>
    <HDRPlus>false</HDRPlus>
    <logging>false</logging>
  </options>
</vdd_settings>
"@

Set-Content -Path $xmlPath -Value $xmlContent -Encoding UTF8
Write-Host "Wrote virtual display config: $xmlPath" -ForegroundColor Green

# Restart VDD device so new settings take effect
$dev = Get-PnpDevice -Class Display -ErrorAction SilentlyContinue | Where-Object {
    $_.FriendlyName -match 'Virtual|MttVDD|Idd' -or $_.InstanceId -match 'MttVDD|IDD'
}
if ($dev) {
    Write-Host "Restarting Virtual Display Driver device..." -ForegroundColor Yellow
    $dev | Disable-PnpDevice -Confirm:$false -ErrorAction SilentlyContinue
    Start-Sleep -Seconds 2
    $dev | Enable-PnpDevice -Confirm:$false -ErrorAction SilentlyContinue
    Start-Sleep -Seconds 2
}

Write-Host "`nActive Display Devices:" -ForegroundColor Cyan
Get-PnpDevice -Class Display | Select-Object FriendlyName, Status, InstanceId | Format-Table -AutoSize
Write-Host "Done! Antigravity will now automatically detect and target the virtual display." -ForegroundColor Green
