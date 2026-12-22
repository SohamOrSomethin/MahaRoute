## D-001 · 2026-12-23 · Windows-native toolchain
Decision: PowerShell + Docker Desktop. No Ubuntu, no Makefile.
Why: One setup for both laptops; OSRM and osmium run in containers anyway.
Owner: Nishtha Reviewed by: Soham

## D-002 · 2026-12-23 · Separate base and adjusted route outputs
Decision: Store `distance_base_m` and `distance_adj_m` as separate distances. Road-class shares, toll flags and climb describe the adjusted route.
Why: The stock and India-adjusted profiles can select different roads, so values from the two routes must not be mixed.
Owner: Nishtha Reviewed by: Soham

## D-003 · 2026-12-23 · Climb is descriptive
Decision: Store `climb_m` as a descriptive route attribute. It does not feed `duration_adj_s`.
Why: Keeping climb separate makes the adjusted profile simpler, easier to test and avoids an unsupported performance-tuning claim.
Owner: Nishtha Reviewed by: Soham

## D-004 · 2026-12-23 · Urban slowdown mechanism
Decision: Apply urban slowdowns through OSRM location-dependent data derived from `urban_areas.geojson`.
Why: Way tags alone do not reliably establish whether a road is inside a town.
Owner: Nishtha Reviewed by: Soham

## D-005 · 2026-12-23 · Route between unique towns
Decision: Generate ordered pairs for unique headquarters towns rather than once per taluka.
Why: Several talukas may map to the same place, and two talukas may share a headquarters town.
Owner: Nishtha Reviewed by: Soham

## D-006 · 2026-12-23 · Pin reproducible inputs
Decision: Pin the OpenStreetMap extract, OSRM image digest and osmium image tag.
Why: Fixed inputs ensure subsequent runs produce the same routes and rows.
Owner: Nishtha Reviewed by: Soham

## D-007 · 2026-12-23 · Map-app times are not validation data
Decision: Use map-app travel times only for an eyeball check. Never save or use them for tuning.
Why: Public map-app estimates include traffic and do not represent the modelled, no-traffic objective.
Owner: Nishtha Reviewed by: Soham

## D-008 · 2026-12-23 · Licences
Decision: Release code under MIT and data under ODbL 1.0, with OpenStreetMap attribution and ODbL share-alike obligations applied to the data.
Why: This separates software and data licences while preserving the terms of the source map data.
Owner: Nishtha Reviewed by: Soham
