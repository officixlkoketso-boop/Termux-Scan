#!/data/data/com.termux/files/usr/bin/bash
set -eu
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
VENDOR="$ROOT/TP SetUp/vendor/BugScanX"
if ! python -c "import InquirerPy, bs4, dns, packaging, pyfiglet, requests, rich, tqdm" >/dev/null 2>&1; then
  python -m pip install -r "$ROOT/termux/requirements.txt"
fi
export PYTHONPATH="$VENDOR${PYTHONPATH:+:$PYTHONPATH}"
exec python -m bugscanx.main
