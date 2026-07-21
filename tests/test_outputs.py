import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def _report():
    return json.loads(REPORT_PATH.read_text())


def test_criterion_1_report_exists():
    """Verifies instruction.md success criterion 1: /app/report.json exists."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_criterion_2_json_object_with_exact_keys():
    """Verifies instruction.md success criterion 2: report is a JSON object with the required keys only."""
    data = _report()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data) == {"total_requests", "unique_ips", "top_path"}


def test_criterion_3_total_requests():
    """Verifies instruction.md success criterion 3: total_requests is 6."""
    assert _report()["total_requests"] == 6


def test_criterion_4_unique_ips():
    """Verifies instruction.md success criterion 4: unique_ips is 3."""
    assert _report()["unique_ips"] == 3


def test_criterion_5_top_path():
    """Verifies instruction.md success criterion 5: top_path is /index.html."""
    assert _report()["top_path"] == "/index.html"
