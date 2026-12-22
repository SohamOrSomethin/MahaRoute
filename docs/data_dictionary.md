# Data dictionary v0

**Origin codes:**
- `S` = taken from a source
- `M` = modelled by the router
- `C` = calculated or decided by us

Every time column in this dataset is a **modelled, car, no-traffic estimate**.

## `places`

One row per unique taluka headquarters town.

| Column | Type | Unit | Origin | Nullable | Meaning or formula |
|---|---|---|---|---|---|
| `place_id` | `text` | `-` | `C` | `no` | Stable identifier, format `P0001`. Primary key. Never reused or renumbered. |
| `name` | `text` | `-` | `S` | `no` | English town/place name from OSM (`name:en` or `name`) and LGD. |
| `aliases` | `text` | `-` | `S` | `yes` | Old and alternate names, separated by `;` (for example `Aurangabad`). Null or empty if none. |
| `district` | `text` | `-` | `S` | `no` | Current LGD district name (matches `talukas.district_name`, e.g. `Ahilyanagar`, `Dharashiv`, `Chhatrapati Sambhajinagar`). |
| `latitude` | `float` | `deg` | `S` | `no` | Town-centre latitude after hand check (`WGS84`, `EPSG:4326`, decimal degrees, 6 decimals; range `15` to `23`). Started from OSM place node and adjusted to main junction/chowk if on outskirts (`> ~500 m`) or far from a road (`> 250 m`). |
| `longitude` | `float` | `deg` | `S` | `no` | Town-centre longitude after hand check (`WGS84`, `EPSG:4326`, decimal degrees, 6 decimals; range `72` to `82`). Started from OSM place node and adjusted to main junction/chowk if on outskirts (`> ~500 m`) or far from a road (`> 250 m`). |
| `osm_node_id` | `int` | `-` | `S` | `yes` | Original OSM `place=city\|town\|village` node ID (`int64`/`bigint`) the point started from. Kept even when coordinates are hand-moved; null if added manually for a `missing` place. |
| `snap_distance_m` | `float` | `m` | `M` | `yes` | Distance from `(longitude, latitude)` to the nearest routable road segment in the OSRM graph (`/nearest`, `adj` profile). Populated during snap checks; places `> 250 m` are fixed or logged in `docs/snap_exceptions.md`. |
| `elevation_m` | `float` | `m` | `C` | `yes` | Ground elevation sampled from Copernicus 30 m DEM (`GLO-30`) at `(longitude, latitude)`. Optional (terrain step); null if terrain is omitted. |
| `verified_by` | `text` | `-` | `C` | `no` | Reviewer who checked the point (for example `soham` or `nishtha`). |
| `verified_on` | `date` | `ISO 8601` | `C` | `no` | Date the point was verified (`YYYY-MM-DD`). |

*Note:* In PostGIS (`sql/schema.sql`), `places` also stores a database-only generated column `geom geography(Point, 4326)` computed from `(longitude, latitude)`.

## `talukas`

One row per official Maharashtra sub-district (taluka), linked to its headquarters place.

| Column | Type | Unit | Origin | Nullable | Meaning or formula |
|---|---|---|---|---|---|
| `taluka_code` | `text` | `-` | `S` | `no` | Official LGD sub-district code (stored as `text` to preserve exact formatting). Primary key. |
| `taluka_name` | `text` | `-` | `S` | `no` | Current official LGD sub-district (taluka) name. |
| `district_name` | `text` | `-` | `S` | `no` | Current official LGD district name (e.g. `Ahilyanagar`, `Dharashiv`, `Chhatrapati Sambhajinagar`). |
| `district_code` | `text` | `-` | `S` | `yes` | Official LGD district code. |
| `hq_place_id` | `text` | `-` | `C` | `no` | Foreign key to `places(place_id)`: place that serves as this taluka's headquarters. Several talukas may share one place. |

*Note:* During preparation (`config/talukas.csv`), working columns `hq_name`, `hq_note`, and `aliases` are used for matching and review; the canonical `talukas` table and database loader use the five columns above.

## `runs`

One row per matrix extraction run, pinning every input needed to reproduce it.

| Column | Type | Unit | Origin | Nullable | Meaning or formula |
|---|---|---|---|---|---|
| `run_id` | `text` | `-` | `C` | `no` | Unique run identifier decided by us (for example `proto-001`, `full-001`). Primary key. |
| `map_date` | `date` | `ISO 8601` | `S` | `no` | Date of the pinned Geofabrik OSM snapshot (`YYYY-MM-DD`, e.g. `2026-12-21` from `india-261221.osm.pbf`). |
| `osm_extract` | `text` | `-` | `S` | `no` | Filename of the clipped OSM extract derived from the pinned Geofabrik snapshot (e.g. `maharashtra_buffer.osm.pbf`). |
| `osm_extract_sha256` | `text` | `-` | `C` | `no` | Lowercase hex SHA-256 checksum of `osm_extract`. |
| `osrm_image` | `text` | `-` | `C` | `no` | Pinned OSRM container image reference with immutable `sha256:...` digest from `config/osrm.env` (also pins stock `/opt/car.lua`). |
| `osrm_version` | `text` | `-` | `S` | `no` | Version text printed by `osrm-routed --version` inside the pinned container. |
| `profile_adj_sha256` | `text` | `-` | `C` | `no` | Lowercase hex SHA-256 checksum of `profiles/car_adj.lua`. |
| `urban_areas_sha256` | `text` | `-` | `C` | `no` | Lowercase hex SHA-256 checksum of `profiles/urban_areas.geojson`. |
| `git_commit` | `text` | `-` | `C` | `yes` | Git commit SHA (`git rev-parse HEAD`) that produced the run. |
| `extraction_started_utc` | `timestamp` | `UTC (ISO 8601)` | `C` | `yes` | UTC timestamp when matrix extraction started (e.g. `2026-12-22T18:30:00Z`; `timestamptz` in PostGIS). |
| `extraction_finished_utc` | `timestamp` | `UTC (ISO 8601)` | `C` | `yes` | UTC timestamp when matrix extraction finished (`timestamptz` in PostGIS). |

## `routes`

One row per ordered pair `(origin_id, destination_id)` per `run_id`, for `origin_id != destination_id`.

| Column | Type | Unit | Origin | Nullable | Meaning or formula |
|---|---|---|---|---|---|
| `origin_id` | `text` | `-` | `C` | `no` | Origin `place_id` (foreign key to `places.place_id`). Part of unique key `(origin_id, destination_id, run_id)`. |
| `destination_id` | `text` | `-` | `C` | `no` | Destination `place_id` (foreign key to `places.place_id`). Part of unique key. Both directions are stored.  |
| `run_id` | `text` | `-` | `C` | `no` | Run identifier (foreign key to `runs.run_id`). Part of unique key. |
| `status` | `text` | `-` | `C` | `no` | One of `ok`, `no_route`, `snap_failed`, `error`. `ok` requires both profiles to return valid routes; failed rows keep null values. |
| `distance_base_m` | `float` | `m` | `M` | `yes` | Road distance of the fastest route in the stock OSRM car profile (`/opt/car.lua`). Non-null iff `status = 'ok'`. |
| `duration_base_s` | `float` | `s` | `M` | `yes` | **Modelled, car, no-traffic estimate** of travel duration for the fastest route in the stock OSRM car profile. Non-null iff `status = 'ok'`. |
| `distance_adj_m` | `float` | `m` | `M` | `yes` | Road distance of the fastest route in the India-adjusted OSRM car profile (`profiles/car_adj.lua`). Non-null iff `status = 'ok'`. |
| `duration_adj_s` | `float` | `s` | `M` | `yes` | **Modelled, car, no-traffic estimate** of travel duration for the fastest route in the adjusted for indian  OSRM car profile (`profiles/car_adj.lua`). Non-null iff `status = 'ok'`. |
| `straight_km` | `float` | `km` | `C` | `yes` | Haversine great-circle distance between `origin_id` and `destination_id` coordinates (`R = 6371.0088 km`). Null when `status != 'ok'`. |
| `detour_ratio_adj` | `float` | `ratio` | `C` | `yes` | `(distance_adj_m / 1000) / straight_km`. Ratio of adjusted road distance to straight-line distance. Null when `status != 'ok'`. |
| `avg_speed_kmh_adj` | `float` | `km/h` | `C` | `yes` | `(distance_adj_m / duration_adj_s) * 3.6`. Implied average speed for the **modelled, car, no-traffic estimate** in the adjusted profile. Null when `status != 'ok'`. |
| `seconds_per_straight_km_adj` | `float` | `s/km` | `C` | `yes` | `duration_adj_s / straight_km`. **Modelled, car, no-traffic estimate** of adjusted travel time per straight-line kilometre. Null when `status != 'ok'`. |
| `matched_share` | `float` | `0-1` | `C` | `yes` | `matched_distance_m / total_annotated_distance_m` on the adjusted route: fraction of OSRM route segment distance matched to an OSM `highway` way edge. Null when `status != 'ok'`. |
| `share_motorway_trunk` | `float` | `0-1` | `C` | `yes` | Share of **matched** distance on the adjusted route along `highway IN ('motorway', 'motorway_link', 'trunk', 'trunk_link')`. Road-class shares sum to `1`. Null when `status != 'ok'`. |
| `share_primary` | `float` | `0-1` | `C` | `yes` | Share of **matched** distance on the adjusted route along `highway IN ('primary', 'primary_link')`. Null when `status != 'ok'`. |
| `share_secondary` | `float` | `0-1` | `C` | `yes` | Share of **matched** distance on the adjusted route along `highway IN ('secondary', 'secondary_link')`. Null when `status != 'ok'`. |
| `share_tertiary` | `float` | `0-1` | `C` | `yes` | Share of **matched** distance on the adjusted route along `highway IN ('tertiary', 'tertiary_link')`. Null when `status != 'ok'`. |
| `share_other` | `float` | `0-1` | `C` | `yes` | Share of **matched** distance on the adjusted route along any other OSM `highway` class (`unclassified`, `residential`, `service`, `living_street`, `track`, `road`, etc.). Null when `status != 'ok'`. |
| `share_paved` | `float` | `0-1` | `C` | `yes` | Share of **matched** distance on the adjusted route with paved OSM `surface` tags (`asphalt`, `concrete`, `paved`, `paving_stones`, `concrete:plates`, `concrete:lanes`, `sett`, `cobblestone`). Surface shares sum to `1`. Null when `status != 'ok'`. |
| `share_unpaved` | `float` | `0-1` | `C` | `yes` | Share of **matched** distance on the adjusted route with unpaved OSM `surface` tags (`unpaved`, `gravel`, `fine_gravel`, `dirt`, `ground`, `earth`, `sand`, `grass`, `mud`, `compacted`, `pebblestone`). Null when `status != 'ok'`. |
| `share_surface_unknown` | `float` | `0-1` | `C` | `yes` | Share of **matched** distance on the adjusted route where OSM `surface` is untagged or unrecognised (untagged stays unknown, never guessed). Null when `status != 'ok'`. |
| `share_maxspeed_tagged` | `float` | `0-1` | `C` | `yes` | Share of **matched** distance on the adjusted route on ways carrying an OSM `maxspeed` tag (`maxspeed IS NOT NULL`). Null when `status != 'ok'`. |
| `toll_flag` | `bool` | `-` | `C` | `yes` | `True` if any matched way on the adjusted route has `toll=yes` or the route passes an OSM node with `barrier=toll_booth`; `False` otherwise. A flag, not a price. Null when `status != 'ok'`. |
| `climb_m` | `float` | `m` | `C` | `yes` | Sum of positive elevation increments along the adjusted route, sampled every `90 m` from Copernicus 30 m DEM and smoothed with a 5-point moving average (ignores bridges/tunnels). Descriptive only; does not feed `duration_adj_s` (D-003). Optional; null when `status != 'ok'` or if terrain is omitted. |

## Rules

- Both directions are stored (`A -> B` and `B -> A` are separate rows; no self-pairs).
- A failed route keeps its row with null times (and null distances, derived metrics, and route attributes) and a `status` (`no_route`, `snap_failed`, or `error`).
- The unique key is `(origin_id, destination_id, run_id)` (origin + destination + run).
- Shares are fractions between `0` and `1` (road-class and surface shares use **matched** distance on the **adjusted** route as denominator and each group sums to `1`; `matched_share` uses total route distance).
- Every time column (`duration_base_s`, `duration_adj_s`, `seconds_per_straight_km_adj`, and speed implied by them) is a **modelled, car, no-traffic estimate**.

## Clarifications from Appendix A (for review with Nishtha)

- **No columns renamed:** All column names match Appendix A and the planned `sql/schema.sql` / pipeline scripts verbatim.
- **Unpacked grouped rows:** Multi-column rows (`latitude, longitude`, `verified_by, verified_on`, `taluka_name, district_name`, `osm_extract, osm_extract_sha256`, `osrm_image, osrm_version`, `profile_adj_sha256, urban_areas_sha256`, `extraction_started_utc, extraction_finished_utc`, `origin_id, destination_id, run_id`, and `share_*`) are expanded to one row per column so each column has an explicit `Origin`, `Unit`, and `Meaning or formula` (and can be checked 1-to-1 against release Parquet columns).
- **Timestamp type fix:** `extraction_started_utc` and `extraction_finished_utc` use `timestamp` (`timestamptz` in PostGIS) rather than `time` (time-of-day without date), matching ISO 8601 UTC timestamps.
- **Nullable alignment:** `places.verified_on` and `runs.osrm_version` are `no` (non-null) per Appendix A; `sql/schema.sql` should enforce `NOT NULL` on both for final loads.
- **Coordinate precision & integer width:** `latitude`/`longitude` require 64-bit floats (`double precision`) to preserve 6 decimal places without rounding loss; `osm_node_id` requires 64-bit integers (`int64`/`bigint`).
