$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
Add-Type -AssemblyName System.Speech
$voice=New-Object System.Speech.Synthesis.SpeechSynthesizer
foreach($call in (Get-Content -Raw calls.json | ConvertFrom-Json)){
 if(!$call.recordingAvailable){continue}
 foreach($i in 0,1){
 $voice.SelectVoice(@('Microsoft David Desktop','Microsoft Zira Desktop')[$i])
 $voice.SetOutputToWaveFile((Join-Path $PWD "$($call.id)-$i.wav"))
 $voice.Speak($call.lines[$i])
 $voice.SetOutputToNull()
 }
}
$voice.Dispose()
