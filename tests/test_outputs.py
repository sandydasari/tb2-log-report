import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Expected values are derived from the fixed environment/access.log shipped in the
# image: 6 non-empty lines, 3 distinct client IPs (192.168.0.1, 192.168.0.2,
# 10.0.0.5), and /index.html requested 3 times (more than any other path).
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def load_report():
    assert REPORT.exists(), "no /app/report.json found"
    with REPORT.open() as f:
        return json.load(f)


def test_report_is_json_object_with_exact_keys():
    """Success criterion 1: /app/report.json exists, is valid JSON, and is a single
    object with exactly the keys total_requests, unique_ips, top_path."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"unexpected keys: {sorted(report.keys())}"
    )


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty log
    lines (6 for the shipped access.log)."""
    report = load_report()
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, "
        f"got {report['total_requests']!r}"
    )


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IP
    addresses (3 for the shipped access.log)."""
    report = load_report()
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, got {report['unique_ips']!r}"
    )


def test_top_path():
    """Success criterion 4: top_path is the most-requested path
    (/index.html for the shipped access.log)."""
    report = load_report()
    assert report["top_path"] == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, got {report['top_path']!r}"
    )
