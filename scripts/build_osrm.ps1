param([Parameter(Mandatory)][ValidateSet('base','adj')][string]$Name,
 [string]$Pbf = 'data/interim/maharashtra_buffer.osm.pbf')
$ErrorActionPreference = 'Stop'
$img = ((Get-Content config/osrm.env | Select-String '^OSRM_IMAGE=').Line -replace '^OSRM_IMAGE=','').Trim()
$dir = "data/osrm/$Name"
New-Item -ItemType Directory -Force $dir, profiles | Out-Null
Copy-Item $Pbf "$dir/mh.osm.pbf" -Force
$data = (Resolve-Path $dir).Path
$prof = (Resolve-Path profiles).Path
$mounts = @('-v', "${data}:/data", '-v', "${prof}:/profiles")
if ($Name -eq 'base') {
 $extract = @('osrm-extract', '-p', '/opt/car.lua', '/data/mh.osm.pbf')
} else {
 $extract = @('osrm-extract', '-p', '/profiles/car_adj.lua',
 '--location-dependent-data', '/profiles/urban_areas.geojson', '/data/mh.osm.pbf')
}
function Invoke-Step { docker run --rm @mounts $img @args; if ($LASTEXITCODE) { throw "failed: $args" } }
Invoke-Step @extract
Invoke-Step osrm-partition /data/mh.osrm
Invoke-Step osrm-customize /data/mh.osrm
"built data/osrm/$Name"