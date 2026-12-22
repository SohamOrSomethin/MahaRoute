$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force data/interim | Out-Null
docker run --rm -v "${PWD}/data:/data" iboates/osmium:1.19.0 extract `
  --bbox 71,14,83,24 --strategy complete_ways --overwrite `
  -o /data/interim/maharashtra_buffer.osm.pbf /data/raw/india-261221.osm.pbf
if ($LASTEXITCODE) { throw 'osmium failed' }
docker run --rm -v "${PWD}/data:/data" iboates/osmium:1.19.0 fileinfo -e `
  /data/interim/maharashtra_buffer.osm.pbf
