#!/data/data/com.termux/files/usr/bin/bash
set -eu

ROOT="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"

pkg update -y
pkg install -y git python

chmod +x "$ROOT/termux/run-tpscan.sh" "$ROOT/termux/tpscan"
mkdir -p "$PREFIX/bin"
ln -sfn "$ROOT/termux/tpscan" "$PREFIX/bin/tpscan"

if [ ! -d "$HOME/storage/shared" ]; then
  echo "Android shared storage permission is required once."
  termux-setup-storage || true
fi

if [ ! -d "$HOME/storage/shared" ]; then
  echo "Shared storage is still unavailable. Run termux-setup-storage, then run: tpscan"
  exit 0
fi

echo
echo "TP SCAN installed. Run: tpscan"
