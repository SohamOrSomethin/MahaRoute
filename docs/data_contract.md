# Data contract v0

1. Coordinates are WGS84 (EPSG:4326), decimal degrees, 6 decimals.
2. Distances in metres, durations in seconds, shares as 0-1 fractions.
3. `place_id` looks like `P0001`. IDs are never reused or renumbered.
4. A run has `n` places and exactly `n*(n-1)` route rows (no self-pairs).
5. `status` is one of: `ok`, `no_route`, `snap_failed`, `error`.
6. `status` `ok` => all four time/distance columns are non-null.
7. `status` not `ok` => those columns are null (never filled in).
8. `(origin_id, destination_id, run_id)` is unique.
9. Timestamps are UTC, ISO 8601.
10. Release files are named `routes_YYYY-MM-DD.parquet` / `.csv` (plus `.csv.gz` if gzipped).

## Place & taluka integrity (hard rules)

11. **Maharashtra coordinate bounds:** Every `places` row has `15 <= latitude <= 23` and `72 <= longitude <= 82`, with `verified_by` and `verified_on` (`YYYY-MM-DD`) non-null.
12. **No duplicate places:** No two distinct `place_id` rows in `places` are closer than `300 m` (measured in metric CRS `EPSG:7755`).
13. **Taluka coverage & uniqueness:** Every `taluka_code` in `talukas` is unique and non-null, all 36 Maharashtra districts are represented, and every taluka maps to exactly one existing `places.place_id` via `hq_place_id`.
14. **Snap distance check:** Every place has a recorded `snap_distance_m` before the full run; any place with `snap_distance_m > 250 m` must be corrected or explicitly explained in `docs/snap_exceptions.md`.

## Route & attribute integrity (hard rules)

15. **Referential integrity:** Every `origin_id` and `destination_id` in `routes` exists in `places.place_id` with `origin_id != destination_id`, and every `run_id` exists in `runs.run_id`.
16. **Directional completeness:** Every `origin_id` in a run has exactly `n - 1` rows (both `A -> B` and `B -> A` are present).
17. **Non-negative core metrics & strict failure handling:** When `status == "ok"`, `distance_base_m`, `duration_base_s`, `distance_adj_m`, and `duration_adj_s` are all non-null and `>= 0`, and `straight_km > 0`. When `status != "ok"`, all four core columns and all route-derived/attribute columns (`detour_ratio_adj`, `avg_speed_kmh_adj`, `seconds_per_straight_km_adj`, `matched_share`, `share_*`, `toll_flag`, `climb_m`) are null—even if only one profile failed.
18. **Share bounds & sums:** All `share_*` columns lie in `[0, 1]`, and `matched_share` lies in `[0, 1.0001]` (allowing float rounding). On `status == "ok"` rows, road-class shares (`share_motorway_trunk + share_primary + share_secondary + share_tertiary + share_other`) and surface shares (`share_paved + share_unpaved + share_surface_unknown`) each sum to `1` within `0.001`.
19. **Honest unknowns & descriptive fields:** Missing OSM `surface` or `maxspeed` tags are never imputed (`share_surface_unknown` and `1 - share_maxspeed_tagged`). `toll_flag` is boolean only, never a price. `climb_m` is descriptive only and never alters `duration_adj_s`; if terrain is omitted, `climb_m` is null on all rows or excluded from the release.

## Soft sanity thresholds (warnings logged for review)

Flagged rows do not fail the build automatically, but every hit must be triaged and recorded in `docs/validation_report.md`:

20. **Detour ratio:** `detour_ratio_adj` outside `[0.99, 3.5]`.
21. **Implied speed:** `avg_speed_kmh_adj` outside `[5, 110]` km/h.
22. **Way-matching coverage:** `matched_share < 0.99` on any `status == "ok"` route.
23. **Directional asymmetry:** `duration_adj_s(A -> B) / duration_adj_s(B -> A)` outside `[0.75, 1.33]`.
24. **Profile ratio:** `duration_adj_s / duration_base_s` outside `[0.8, 3.0]`.

## Provenance, reproducibility & release

25. **Pinned run metadata:** Every `runs` row records `map_date` (`YYYY-MM-DD`), `osm_extract`, `osm_extract_sha256`, `osrm_image` (`sha256:...` digest), `osrm_version`, `profile_adj_sha256`, `urban_areas_sha256`, and `git_commit`.
26. **Schema parity:** Every column in the released `routes` Parquet/CSV matches `docs/data_dictionary.md` 1-to-1 (enforced by automated tests).
27. **Reproducible content & honest labelling:** Re-running the pipeline from pinned inputs produces identical content hashes (ignoring timestamps). All release documentation, metadata, and tables label every time column as a **modelled, car, no-traffic estimate** and include OpenStreetMap ODbL 1.0 attribution.
