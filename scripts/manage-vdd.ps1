<#
.SYNOPSIS
    Enable, disable, or restart the Virtual Display Driver device (Admin required for state changes).
#>
[CmdletBinding()]
param(
    [ValidateSet("status", "enable", "disable", "restart")]
    [string]$Action = "status"
)

$devs = Get-PnpDevice -Class Display -ErrorAction SilentlyContinue | Where-Object {
    $_.FriendlyName -match 'Virtual|MttVDD|Idd|Parsec|spacedesk' -or $_.InstanceId -match 'MttVDD|IDD'
}

if ($Action -eq "status") {
    if (-not $devs) {
        Write-Output "No Virtual Display Driver device installed."
        exit 0
    }
    $devs | Select-Object FriendlyName, Status, InstanceId | Format-Table -AutoSize
    exit 0
}

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator
)
if (-not $isAdmin) {
    Write-Error "Action '$Action' requires Administrator privileges."
    exit 1
}

if (-not $devs) {
    Write-Error "No Virtual Display Driver device found. Run install-vdd-admin.cmd first."
    exit 1
}

switch ($Action) {
    "enable" {
        $devs | Enable-PnpDevice -Confirm:$false
        Write-Host "Virtual Display enabled." -ForegroundColor Green
    }
    "disable" {
        $devs | Disable-PnpDevice -Confirm:$false
        Write-Host "Virtual Display disabled." -ForegroundColor Yellow
    }
    "restart" {
        $devs | Disable-PnpDevice -Confirm:$false
        Start-Sleep -Seconds 2
        $devs | Enable-PnpDevice -Confirm:$false
        Write-Host "Virtual Display restarted." -ForegroundColor Green
    }
}
