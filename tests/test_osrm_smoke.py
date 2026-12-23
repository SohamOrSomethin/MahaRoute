"""Smoke test for the local OSRM base routing server."""

import pytest
import requests

URL = "http://localhost:5000/route/v1/driving/73.8567,18.5204;72.8777,19.0760?overview=false"


def _up() -> bool:
    """Return True when the local OSRM base server answers OK."""
    try:
        return requests.get(URL, timeout=2).ok
    except requests.RequestException:
        return False


@pytest.mark.skipif(not _up(), reason="OSRM base server is not running")
def test_pune_mumbai_is_plausible() -> None:
    """Verify Pune-Mumbai base route distance and duration fall in plausible bounds."""
    resp = requests.get(URL, timeout=10)
    resp.raise_for_status()
    r = resp.json()["routes"][0]
    assert 120_000 < r["distance"] < 180_000
    assert 1.5 * 3600 < r["duration"] < 4 * 3600
