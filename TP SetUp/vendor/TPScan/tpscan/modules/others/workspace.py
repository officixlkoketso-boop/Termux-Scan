import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
TERMUX_STORAGE = Path.home() / "storage" / "shared"


def _workspace_root():
    """Return the user data root, using shared Android storage on Termux."""
    configured = os.environ.get("TP_SCANNER_FILES_ROOT")
    if configured:
        return Path(configured).expanduser()

    termux_prefix = os.environ.get("PREFIX", "")
    if os.environ.get("TERMUX_VERSION") or "com.termux" in termux_prefix:
        return TERMUX_STORAGE / "TP Scanner Files"

    return ROOT / "workspace"


WORKSPACE_ROOT = _workspace_root()
HOST_SCANNER_DIR = WORKSPACE_ROOT / "Host Scanner"
CDN_LOOKUP_DIR = WORKSPACE_ROOT / "CDN Lookup"
ALL_FILES_DIR = WORKSPACE_ROOT / "All Files"


def ensure_workspace():
    if (os.environ.get("TERMUX_VERSION") or "com.termux" in os.environ.get("PREFIX", "")) and not TERMUX_STORAGE.is_dir():
        raise RuntimeError("Termux shared storage is unavailable; run termux-setup-storage first.")
    for directory in (HOST_SCANNER_DIR, CDN_LOOKUP_DIR, ALL_FILES_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    return HOST_SCANNER_DIR, CDN_LOOKUP_DIR, ALL_FILES_DIR


def read_hosts(value: str):
    candidate = Path(value.strip()).expanduser()
    if candidate.is_file():
        return [line.strip() for line in candidate.read_text(encoding="utf-8", errors="ignore").splitlines() if line.strip()]
    return [value.strip()] if value.strip() else []
