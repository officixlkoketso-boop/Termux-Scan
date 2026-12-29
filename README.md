# TP SCAN on Termux

This repository is the Termux distribution of TP SCAN. It is a terminal host
scanner for authorized testing and includes the Host Scanner, Port Scanner,
CDN Lookup, Host Info, and Help pages.

## Install and run

```sh
pkg update -y
pkg install -y git python
termux-setup-storage
git clone https://github.com/officixlkoketso-boop/Termux-Scan.git
cd Termux-Scan
bash install.sh
```

The installer creates a global `tpscan` command. After installation, start the
scanner any time with:

```sh
tpscan
```

The installer creates this shared-storage layout:

```text
$HOME/storage/shared/TP Scanner Files/
├── Host Scanner/
├── CDN Lookup/
└── All Files/
```

Input files go in `All Files/`; feature output is kept under `Host Scanner/`
and `CDN Lookup/`.

This is scanner code only. It does not include V2Ray/Xray binaries or start a
VPN tunnel.
