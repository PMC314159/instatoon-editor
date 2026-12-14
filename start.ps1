$ErrorActionPreference = 'Stop'
$editorRoot = $PSScriptRoot
$serverPort = 5178
$existingEditor = $false
try {
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:$serverPort" -UseBasicParsing -TimeoutSec 2
    $existingEditor = $response.Content -match 'cutgl-editor'
} catch {}
if (-not $existingEditor) {
    $portProbe = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Loopback, 0)
    $portProbe.Start()
    $serverPort = $portProbe.LocalEndpoint.Port
    $portProbe.Stop()
    Start-Process -FilePath 'python' -ArgumentList @('-m', 'http.server', "$serverPort", '--bind', '127.0.0.1') -WorkingDirectory $editorRoot -WindowStyle Hidden
    Start-Sleep -Milliseconds 800
}
Start-Process "http://127.0.0.1:$serverPort"
