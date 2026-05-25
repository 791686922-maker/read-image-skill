param(
    [string]$Inbox = "$env:USERPROFILE\.claude\image-inbox"
)

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

if (-not [System.Windows.Forms.Clipboard]::ContainsImage()) {
    Write-Error "Clipboard does not contain an image."
    exit 2
}

New-Item -ItemType Directory -Force -Path $Inbox | Out-Null

$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$imagePath = Join-Path $Inbox "screenshot-$timestamp.png"

$image = [System.Windows.Forms.Clipboard]::GetImage()
try {
    $image.Save($imagePath, [System.Drawing.Imaging.ImageFormat]::Png)
}
finally {
    $image.Dispose()
}

$prompt = "Use `$read-image to read $imagePath"
[System.Windows.Forms.Clipboard]::SetText($prompt)

Write-Output $prompt
