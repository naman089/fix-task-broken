import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")


def _ground_truth():
    """Recompute the true answer directly from the log file, independent of solve.py."""
    total = 0
    ips = set()
    paths = Counter()
    with LOG_PATH.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top_path = paths.most_common(1)[0][0]
    return total, len(ips), top_path


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json (success criterion 1)"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_is_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    _load_report()


def test_total_requests():
    """Success criterion 2: total_requests matches the true count of log lines."""
    expected_total, _, _ = _ground_truth()
    report = _load_report()
    assert "total_requests" in report, "report.json is missing 'total_requests'"
    assert report["total_requests"] == expected_total, (
        f"total_requests should be {expected_total}, got {report['total_requests']}"
    )


def test_unique_ips():
    """Success criterion 3: unique_ips matches the true count of distinct client IPs."""
    _, expected_unique_ips, _ = _ground_truth()
    report = _load_report()
    assert "unique_ips" in report, "report.json is missing 'unique_ips'"
    assert report["unique_ips"] == expected_unique_ips, (
        f"unique_ips should be {expected_unique_ips}, got {report['unique_ips']}"
    )


def test_top_path():
    """Success criterion 4: top_path matches the most frequently requested path."""
    _, _, expected_top_path = _ground_truth()
    report = _load_report()
    assert "top_path" in report, "report.json is missing 'top_path'"
    assert report["top_path"] == expected_top_path, (
        f"top_path should be {expected_top_path!r}, got {report.get('top_path')!r}"
    )
