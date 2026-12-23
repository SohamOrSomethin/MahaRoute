param([ValidateSet('base','adj')][string]$Name = 'base', [int]$Port = 5000)
$img = ((Get-Content config/osrm.env | Select-String '^OSRM_IMAGE=').Line -replace '^OSRM_IMAGE=','').Trim()
$dir = (Resolve-Path "data/osrm/$Name").Path
docker run --rm --name "osrm_$Name" -p "${Port}:5000" -v "${dir}:/data" $img `
 osrm-routed --algorithm mld --max-table-size 1000 /data/mh.osrm
