"""Share of OSM road length that carries each tag, by highway class.

Run: uv run python -m maharoute.tag_coverage data/interim/maharashtra_buffer.osm.pbf
"""

from collections import defaultdict
from pathlib import Path
import sys

import osmium
import pandas as pd

KEYS = ["maxspeed", "surface", "smoothness", "toll", "lanes"]


class Coverage(osmium.SimpleHandler):
    """Accumulate road length and tagged road length by OSM highway class."""

    def __init__(self) -> None:
        """Initialize road-length accumulators."""
        super().__init__()
        self.km: dict[str, float] = defaultdict(float)
        self.tagged: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))

    def way(self, w: osmium.osm.Way) -> None:
        """Add a way's haversine length to its highway class and present keys."""
        hw = w.tags.get("highway")
        if hw is None:
            return
        try:
            km = osmium.geom.haversine_distance(w.nodes) / 1000
        except osmium.InvalidLocationError:
            return
        self.km[hw] += km
        for k in KEYS:
            if k in w.tags:
                self.tagged[hw][k] += km


def build_table(handler: Coverage) -> pd.DataFrame:
    """Summarize collected lengths into a sorted DataFrame of percentages."""
    cols = ["highway", "km", *(f"{k}_pct" for k in KEYS)] #every key is a column
    rows = []
    for hw, km in sorted(handler.km.items(), key=lambda kv: -kv[1]): #iterate over hw class,total km and sort desc
        row: dict[str, str | int | float] = {"highway": hw, "km": round(km)} #every row is a highway class
        for k in KEYS:
            row[f"{k}_pct"] = round(100 * handler.tagged[hw][k] / km, 1) if km > 0 else 0.0 #percentage of each key
        rows.append(row) #append row to list
    return pd.DataFrame(rows, columns=cols) #return dataframe


def format_table(df: pd.DataFrame) -> str:
    """Format the summary table as Markdown, falling back to plain text if tabulate is absent."""
    try:
        return df.to_markdown(index=False)
    except ImportError:
        return df.to_string(index=False)


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for computing OSM tag coverage from an extract file."""
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print(
            "Usage: uv run python -m maharoute.tag_coverage <path-to-osm-file>",
            file=sys.stderr,
        )
        return 2
    pbf_path = Path(args[0])
    if not pbf_path.is_file():
        print(f"File not found: {pbf_path}", file=sys.stderr)
        return 1

    handler = Coverage()
    handler.apply_file(str(pbf_path), locations=True)
    df = build_table(handler)
    print(format_table(df))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
