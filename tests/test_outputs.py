import json
from pathlib import Path

REPORT = Path("/app/report.json")

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def load_report():
    assert REPORT.exists(), "report.json not found"
    return json.loads(REPORT.read_text())


def test_output_file_exists():
    """Success Criterion 5: Write the JSON report to /app/report.json."""
    assert REPORT.exists(), "report.json not found"


def test_total_requests():
    """Success Criterion 2: Count the total number of requests."""
    data = load_report()
    assert data["total_requests"] == EXPECTED["total_requests"]


def test_unique_ips():
    """Success Criterion 3: Count the number of unique client IP addresses."""
    data = load_report()
    assert data["unique_ips"] == EXPECTED["unique_ips"]


def test_top_path():
    """Success Criterion 4: Find the most frequently requested path."""
    data = load_report()
    assert data["top_path"] == EXPECTED["top_path"]


def test_report_schema():
    """Success Criterion 5: Report contains exactly the required JSON fields."""
    data = load_report()

    assert set(data.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }

    assert isinstance(data["total_requests"], int)
    assert isinstance(data["unique_ips"], int)
    assert isinstance(data["top_path"], str)
