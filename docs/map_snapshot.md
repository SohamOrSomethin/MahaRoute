# Map snapshot

## Source file
- Name: `india-261221.osm.pbf` (Geofabrik dated snapshot, 21 Dec 2026)
- URL: https://download.geofabrik.de/asia/india/india-261221.osm.pbf
- Size: 1,725,209,808 bytes
- MD5: `bbe86d1c59ec930b5b6bc34453d072d9` (matches Geofabrik's `.md5` file)
- SHA-256: `06C7DB38223D31299A3D3C17CB5FF1C7A4562155BED43C7D37CF4BE02AC614E3`

## Clipped file
- Name: `data/interim/maharashtra_buffer.osm.pbf`
- Command: `osmium extract --bbox 71,14,83,24 --strategy complete_ways` (osmium 1.19.0 image, digest `sha256:b051860d7c60841f9cea53a7a2dc61340f042900f0632d5ab9aca78641e16089`)
- Size: 494,818,431 bytes
- SHA-256: `B8C79C83A2C8AF00CEB9452FD0CC21E2C120506FDFE0465E51577D405E294389`
- Nodes: 77,908,575; ways: 9,009,173; relations: 73,666
- Newest object timestamp: 2026-12-21T20:55:07Z

## Why this box
Longitude 71 to 83, latitude 14 to 24 keeps roads that leave Maharashtra
(Goa, Karnataka, Telangana, Chhattisgarh, Madhya Pradesh, Gujarat), so routes are not cut at the border.

## Note
The header of the clipped file reports a bounding box of (67.9, -0.75, 100.2, 26.9), much larger than the
requested box. `complete_ways` keeps whole ways and relations that touch the box, so a few very long
objects (borders, long routes) pull in distant nodes. Routing inside Maharashtra is unaffected.
The raw file is the pinned input: keep a copy outside this laptop.
