#!/data/data/com.termux/files/usr/bin/bash
set -eu
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
VENDOR="$ROOT/TP SetUp/vendor/TPScan"
if command -v termux-setup-storage >/dev/null 2>&1 && [ ! -d "$HOME/storage/shared" ]; then
  termux-setup-storage || true
fi
if [ ! -d "$HOME/storage/shared" ]; then
  echo "Shared storage is unavailable. Run: termux-setup-storage"
  exit 1
fi
export TP_SCANNER_FILES_ROOT="$HOME/storage/shared/TP Scanner Files"
if ! python -c "import InquirerPy, bs4, dns, packaging, pyfiglet, requests, rich, tqdm" >/dev/null 2>&1; then
  python -m pip install -r "$ROOT/termux/requirements.txt"
fi
export PYTHONPATH="$VENDOR${PYTHONPATH:+:$PYTHONPATH}"
exec python -m tpscan.main
