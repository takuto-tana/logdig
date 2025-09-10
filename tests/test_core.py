from pathlib import Path
from logdig.core import scan

def test_scan_counts(tmp_path: Path):
    p = tmp_path / "a.log"
    p.write_text("2025-01-01 00:00:00 [ERROR] x\n")
    c = scan(tmp_path, "ERROR")
    assert c["2025-01-01"] == 1