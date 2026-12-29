# TP SCAN on Termux

This repository is the Termux distribution of TP SCAN. It is a terminal host
scanner for authorized testing and includes the Host Scanner, Port Scanner,
CDN Lookup, Host Info, and Help pages.

## Install and run

```sh
pkg update
pkg install git python
git clone https://github.com/officixlkoketso-boop/Termux-Scan.git
cd Termux-Scan
bash termux/run-tpscan.sh
```

The launcher installs Python dependencies on the first run. Input files go in
`TP SetUp/workspace/All Files/`; feature output is kept under `Host Scanner/`
and `CDN Lookup/`.

This is scanner code only. It does not include V2Ray/Xray binaries or start a
VPN tunnel.
