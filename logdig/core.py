from pathlib import Path
from collections import Counter
import re, gzip

_DATE_PATS = [
    r'(?P<d>\d{4}-\d{2}-\d{2})[ T]\d{2}:\d{2}:\d{2}',
    r'(?P<d>\d{4}/\d{2}/\d{2}) \d{2}:\d{2}:\d{2}',
]

def _extract_date(line: str) -> str | None:
    for pat in _DATE_PATS:
        m = re.search(pat, line)
        if m:
            return m.group('d').replace('/', '-')
    return None

def _iter_lines(fp: Path):
    opener = gzip.open if fp.suffix == '.gz' else open
    with opener(fp, 'rt', encoding='utf-8', errors='ignore') as f:
        for line in f:
            yield line

def scan(root: Path, pattern: str = "ERROR", ext: str = "log") -> Counter[str]:
    rx = re.compile(pattern)
    counts: Counter[str] = Counter()
    files = list(root.rglob(f"*.{ext}")) if ext else list(root.rglob("*"))
    for fp in files:
        for line in _iter_lines(fp):
            if rx.search(line):
                d = _extract_date(line) or "UNKNOWN"
                counts[d] += 1
    return counts
