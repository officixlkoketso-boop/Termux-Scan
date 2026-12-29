# TP SCAN on Termux

This launcher runs the TP SCAN interface built from the scanner’s current
Host Scanner, Port Scanner, CDN Lookup, Host Info, and Help pages.

From the cloned `Termux-Scan` project root in Termux:

```sh
pkg update
pkg install git python
termux-setup-storage
bash termux/run-tpscan.sh
```

The first run installs the Python dependencies. Later runs reuse them:

```sh
bash termux/run-tpscan.sh
```

Put authorized host-list files in:

```text
$HOME/storage/shared/TP Scanner Files/All Files/
```

This repository is the TP SCAN host-testing interface. It does not bundle
V2Ray/Xray binaries or start VPN tunnels.
