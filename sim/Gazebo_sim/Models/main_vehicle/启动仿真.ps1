$ErrorActionPreference = 'Stop'
$linuxPath = (wsl -d Ubuntu-24.04 -- wslpath -a $PSScriptRoot).Trim()
wsl -d Ubuntu-24.04 -- bash ($linuxPath + '/run.sh')
