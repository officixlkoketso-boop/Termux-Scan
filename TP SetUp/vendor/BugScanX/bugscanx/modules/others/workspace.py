from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
HOST_SCANNER_DIR = ROOT / "workspace" / "Host Scanner"
CDN_LOOKUP_DIR = ROOT / "workspace" / "CDN Lookup"
ALL_FILES_DIR = ROOT / "workspace" / "All Files"


def ensure_workspace():
    for directory in (HOST_SCANNER_DIR, CDN_LOOKUP_DIR, ALL_FILES_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    return HOST_SCANNER_DIR, CDN_LOOKUP_DIR, ALL_FILES_DIR


def read_hosts(value: str):
    candidate = Path(value.strip()).expanduser()
    if candidate.is_file():
        return [line.strip() for line in candidate.read_text(encoding="utf-8", errors="ignore").splitlines() if line.strip()]
    return [value.strip()] if value.strip() else []
