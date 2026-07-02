import json
from pathlib import Path
import pytest

@pytest.fixture
def report_data():
    assert Path("/app/report.json").exists(), "report.json not found"
    with open("/app/report.json") as f:
        return json.load(f)

def test_total_requests(report_data):
    """Criterion 1: `total_requests`: The total number of requests in the log."""
    assert report_data.get("total_requests") == 6, "Incorrect total_requests"

def test_unique_ips(report_data):
    """Criterion 2: `unique_ips`: The number of unique client IP addresses."""
    assert report_data.get("unique_ips") == 3, "Incorrect unique_ips"

def test_top_path(report_data):
    """Criterion 3: `top_path`: The most popular path (the path with the most requests)."""
    assert report_data.get("top_path") == "/index.html", "Incorrect top_path"
