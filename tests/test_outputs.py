import json
from pathlib import Path


def load_report():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json was not created"

    with report_path.open() as f:
        return json.load(f)


def test_total_requests():
    """Success criterion 1: Count the total number of requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: Count the number of unique client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: Determine the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_output_schema():
    """Success criterion 4: Output valid JSON with the required fields."""
    report = load_report()
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }
