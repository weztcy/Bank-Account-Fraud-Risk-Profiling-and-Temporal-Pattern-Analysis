param(
    [string]$OutPath = "visualization\pbi_window_check.png"
)

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes

Add-Type @"
using System;
using System.Runtime.InteropServices;
public class Win32PBI {
    [StructLayout(LayoutKind.Sequential)]
    public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }

    [DllImport("user32.dll")]
    public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);

    [DllImport("user32.dll")]
    public static extern bool SetForegroundWindow(IntPtr hWnd);

    [DllImport("user32.dll")]
    public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);

    [DllImport("user32.dll")]
    public static extern bool PrintWindow(IntPtr hwnd, IntPtr hdcBlt, uint nFlags);
}
"@

$procs = Get-Process PBIDesktop -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 }
if (-not $procs) {
    Write-Error "No Power BI Desktop window found."
    exit 1
}

$p = $procs | Select-Object -First 1
$hwnd = $p.MainWindowHandle
Write-Output "Found PBI Window: '$($p.MainWindowTitle)' Handle=$hwnd"

# Maximize window (SW_MAXIMIZE = 3)
[Win32PBI]::ShowWindow($hwnd, 3) | Out-Null
[Win32PBI]::SetForegroundWindow($hwnd) | Out-Null
Start-Sleep -Milliseconds 1200

$rect = New-Object Win32PBI+RECT
[Win32PBI]::GetWindowRect($hwnd, [ref]$rect) | Out-Null
$w = $rect.Right - $rect.Left
$h = $rect.Bottom - $rect.Top
Write-Output "Window Rect: L=$($rect.Left) T=$($rect.Top) W=$w H=$h"

$bmp = New-Object System.Drawing.Bitmap($w, $h)
$g = [System.Drawing.Graphics]::FromImage($bmp)
# Try PrintWindow with PW_RENDERFULLCONTENT (2) first, fallback to CopyFromScreen
$hdc = $g.GetHdc()
$ok = [Win32PBI]::PrintWindow($hwnd, $hdc, 2)
$g.ReleaseHdc($hdc)
if (-not $ok) {
    $g.CopyFromScreen($rect.Left, $rect.Top, 0, 0, (New-Object System.Drawing.Size($w, $h)))
}
$g.Dispose()

$dir = Split-Path -Parent $OutPath
if ($dir -and -not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir | Out-Null }
$bmp.Save($OutPath, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Output "Saved screenshot to $OutPath ($w x $h)"
