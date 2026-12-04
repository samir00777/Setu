"""bluetooth_control.py - turn Bluetooth on or off, or check it.

Standalone file. Run it with:  python bluetooth_control.py   (it only prints the state)
Needs only Windows PowerShell. Returns 'On', 'Off', or None if there is no Bluetooth adapter.
bluetooth_state()   bluetooth_on()   bluetooth_off()
"""
import os
import subprocess
import tempfile

RADIO_SCRIPT = r"""
param([string]$Kind, [string]$Action)
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Await($op, $type) {
    $task = $asTask.MakeGenericMethod($type).Invoke($null, @($op))
    $task.Wait(-1) | Out-Null
    $task.Result
}
[void][Windows.Devices.Radios.Radio,Windows.System.Devices,ContentType=WindowsRuntime]
$listType = [System.Collections.Generic.IReadOnlyList[Windows.Devices.Radios.Radio]]
function Get-TheRadio { (Await ([Windows.Devices.Radios.Radio]::GetRadiosAsync()) $listType) | Where-Object { $_.Kind.ToString() -eq $Kind } | Select-Object -First 1 }
[void](Await ([Windows.Devices.Radios.Radio]::RequestAccessAsync()) ([Windows.Devices.Radios.RadioAccessStatus]))
$radio = Get-TheRadio
if (-not $radio) { Write-Output 'NONE'; exit 0 }
if ($Action -eq 'on' -or $Action -eq 'off') {
    $state = if ($Action -eq 'on') { [Windows.Devices.Radios.RadioState]::On } else { [Windows.Devices.Radios.RadioState]::Off }
    [void](Await ($radio.SetStateAsync($state)) ([Windows.Devices.Radios.RadioAccessStatus]))
    Start-Sleep -Milliseconds 500
    $radio = Get-TheRadio
}
Write-Output $radio.State.ToString()
"""


def _radio(kind, action):
    folder = tempfile.mkdtemp()
    ps1 = os.path.join(folder, "radio.ps1")
    with open(ps1, "w", encoding="utf-8-sig") as f:
        f.write(RADIO_SCRIPT)
    try:
        run = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1, kind, action],
            capture_output=True, text=True, timeout=60)
    finally:
        os.remove(ps1)
        os.rmdir(folder)
    out = run.stdout.strip().splitlines()
    return out[-1] if out else None


def bluetooth_state():
    state = _radio("Bluetooth", "get")
    return None if state == "NONE" else state


def bluetooth_on():
    return _radio("Bluetooth", "on")


def bluetooth_off():
    return _radio("Bluetooth", "off")


if __name__ == "__main__":
    print("Bluetooth:", bluetooth_state())
