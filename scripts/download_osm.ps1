$ErrorActionPreference = 'Stop'
$name = 'india-261221.osm.pbf'                 # dated snapshot of 21 Dec 2026, about 1.7 GB
$url  = "https://download.geofabrik.de/asia/india/$name"
New-Item -ItemType Directory -Force data/raw | Out-Null
curl.exe -L --fail -C - -o "data/raw/$name" $url        # -C - resumes a partial download
curl.exe -L --fail -o "data/raw/$name.md5" "$url.md5"
$want = ((Get-Content "data/raw/$name.md5") -split '\s+')[0]
$got  = (Get-FileHash "data/raw/$name" -Algorithm MD5).Hash.ToLower()
if ($want -ne $got) { throw "MD5 mismatch: expected $want, got $got" }
"OK  $name"
"sha256: " + (Get-FileHash "data/raw/$name" -Algorithm SHA256).Hash
