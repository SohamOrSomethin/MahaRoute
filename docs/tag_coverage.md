# Tag coverage

## OSM tag notes (India)

- `highway`: Maps India's road hierarchy from greenfield access-controlled National Expressways (`motorway`, e.g. Mumbai–Pune Expressway) and National Highways/major urban arterials (`trunk`, plus `motorroad=yes`/`expressway=yes` on upgraded NHs) through State Highways (`primary`), Major District Roads (`secondary`), Other District Roads (`tertiary`), Village Roads (`unclassified`), residential/narrow old-city streets (`residential`/`living_street`), rural kuccha tracks (`track`), and unverified satellite traces (`road`).
- `surface`: Records the physical road-layer material — paved (`asphalt`, `concrete`, `paved`, `paving_stones`, `sett`, `cobblestone`) versus unpaved (`unpaved`, `compacted`, `gravel`, `dirt`, `earth`, `sand`) — separating blacktop highways from rural kuccha `tertiary`/`unclassified` roads and `track`s.
- `smoothness`: Grades physical evenness and passability independent of material (`excellent`/`good`/`intermediate` for ordinary cars vs. `bad`/`very_bad`/`horrible`/ `impassable` requiring reduced speed or high ground clearance), capturing monsoon damage, potholes, and roadworks even on `surface=asphalt`.
- `maxspeed`: Records posted numeric speed limits in km/h; when untagged, OSM's India statutory defaults for passenger cars are `120 km/h` (motorways), `100 km/h` (rural dual carriageways), and `70 km/h` (urban/rural single carriageways), though local limits and mixed traffic are often lower and explicit tags are sparse.
- `toll`: Marks tolled expressways, National Highways, and bridges with `toll=yes` (plus vehicle exemptions like `toll:motorcycle=no`) and toll plazas with `barrier=toll_booth` or `highway=toll_gantry` nodes (often `payment:fastag=yes`), indicating toll presence only, not price.

## Maharashtra buffer coverage (`data/interim/maharashtra_buffer.osm.pbf`)

| highway                |     km |   maxspeed_pct |   surface_pct |   smoothness_pct |   toll_pct |   lanes_pct |
|:-----------------------|-------:|---------------:|--------------:|-----------------:|-----------:|------------:|
| residential            | 350683 |            0.2 |           2.9 |              0   |        0   |         0.3 |
| unclassified           | 284656 |            0.2 |           6.4 |              0.1 |        0   |         0.3 |
| tertiary               | 265965 |            0.5 |           4.8 |              0.1 |        0   |         1.4 |
| track                  | 103818 |            0   |          65.8 |              0.4 |        0   |         0   |
| secondary              |  88682 |            1.8 |           6.5 |              0.1 |        0   |         3.8 |
| primary                |  72830 |            4.4 |          12   |              0.5 |        0.2 |        12.4 |
| trunk                  |  65539 |           10.9 |          30.7 |              0.8 |        2.3 |        42.8 |
| service                |  48992 |            0.3 |           4.6 |              0.1 |        0   |         0.4 |
| path                   |   8555 |            0   |           9.4 |              0.2 |        0   |         0   |
| construction           |   6469 |            2.1 |           5.1 |              0   |        0.2 |        22.1 |
| motorway               |   4145 |           81.9 |          64.5 |             17.2 |       36.3 |        68   |
| footway                |   2241 |            0   |          16.6 |              1.3 |        0   |         0.1 |
| proposed               |   2224 |            0   |           9.1 |              0   |        0   |         9.1 |
| living_street          |   1850 |            1.6 |           8.5 |              0.3 |        0   |         1.8 |
| trunk_link             |   1398 |            4.1 |          18   |              2.2 |        0.6 |        26.3 |
| road                   |   1130 |            0.2 |           1.8 |              0   |        0   |         0   |
| tertiary_link          |    917 |            1.8 |           4.7 |              0.1 |        0   |         1.7 |
| motorway_link          |    521 |           16.5 |          26.2 |             12.3 |       22.5 |        26.9 |
| pedestrian             |    224 |            0   |          17.3 |              0.4 |        0   |         1   |
| primary_link           |    210 |            3.1 |          21.5 |              1   |        0   |        22.9 |
| cycleway               |    190 |            0.1 |          36.2 |             30.6 |        0   |        11.8 |
| busway                 |    186 |            7.5 |          16.9 |              1.5 |        0   |        32.3 |
| secondary_link         |    162 |            0.4 |          19.9 |              0.3 |        0   |         4.2 |
| steps                  |    155 |            0   |          15   |              0.1 |        0   |         0.1 |
| services               |     62 |            0   |           0.1 |              0   |        0   |         0   |
| bridleway              |     18 |            0   |          29.1 |              0   |        0   |         0   |
| rest_area              |     16 |            0   |           0   |              0   |        0   |         0   |
| classification         |     14 |            0   |           0   |              0   |        0   |         0   |
| raceway                |     12 |            0   |           4.4 |              0   |        0   |         0   |
| bus_guideway           |      8 |            0   |          62.4 |              0   |        0   |        11.9 |
| platform               |      3 |            0   |           0   |              0   |        0   |         0   |
| corridor               |      3 |            0   |           0   |              0   |        0   |         0   |
| bus_stop               |      2 |            0   |           0   |              0   |        0   |         0   |
| NH 44                  |      1 |            0   |           0   |              0   |        0   |         0   |
| stop                   |      0 |            0   |           0   |              0   |        0   |         0   |
| disused                |      0 |            0   |           0   |              0   |        0   |         0   |
| ap                     |      0 |            0   |           0   |              0   |        0   |         0   |
| Sri Lakshmi Apartments |      0 |            0   |           0   |              0   |        0   |         0   |
| elevator               |      0 |            0   |           0   |              0   |        0   |         0   |
| tsec                   |      0 |            0   |           0   |              0   |        0   |         0   |
| crossing               |      0 |            0   |           0   |              0   |        0   |         0   |

Local and rural connector classes dominate mapped length — `residential` (350,683 km), `unclassified` (284,656 km), `tertiary` (265,965 km), and `track` (103,818 km) make up most of the network, while intercity highways (`secondary` 88,682 km, `primary` 72,830 km, `trunk` 65,539 km, and `motorway` 4,145 km) are a much smaller share of total kilometres. Outside `motorway` (81.9% `maxspeed`, 64.5% `surface`, 36.3% `toll`, 68% `lanes`) and `track` (65.8% `surface`), road attribute tags are very sparse: `maxspeed` covers only 0.2%–4.4% across `residential` through `primary` (10.9% on `trunk`), `surface` covers only 2.9%–12% (30.7% on `trunk`), `smoothness` stays below 1% on every class below `motorway`, and `toll` is under 0.3% except on `trunk` (2.3%) and `motorway`/`motorway_link`. Because most non-motorway roads lack explicit `maxspeed`, `surface`, and `smoothness` tags, the adjusted profile (`car_adj.lua`) must set speeds mainly from `highway` class defaults and `urban_areas.geojson` polygons, while surface/smoothness caps act only where tagged and output shares keep untagged roads explicitly marked as unknown.
