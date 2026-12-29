"""Line-by-line CDN lookup with stable columns and reusable workspace files."""

from datetime import datetime
from pathlib import Path
import socket
import requests
from bugscanx.utils.prompts import get_input
from bugscanx.modules.others.host_info import HostScanner
from bugscanx.modules.others.workspace import CDN_LOOKUP_DIR, ensure_workspace, read_hosts


def _provider(scanner: HostScanner):
    try:
        response = requests.get(scanner.url, timeout=5, allow_redirects=False)
        scanner.http_headers = dict(response.headers)
        headers = {k.lower(): str(v).lower() for k, v in response.headers.items()}
    except requests.RequestException:
        headers = {}
    names = []
    cnames = scanner.get_cname_records()
    for provider, indicators in scanner.CDN_PROVIDERS.items():
        if any(key.lower() in headers for key in indicators["headers"]):
            names.append(provider)
            continue
        if any(pattern in cname for cname in cnames for pattern in indicators["cname"]):
            names.append(provider)
    try:
        ips = sorted({item[4][0] for item in socket.getaddrinfo(scanner.host, 443)})
    except socket.gaierror:
        ips = []
    if not names:
        names = ["Not detected"]
    return ", ".join(names), ips, headers


def main():
    ensure_workspace()
    value = get_input("Enter domain or TXT file from All Files", validators="required")
    hosts = read_hosts(value)
    if not hosts:
        print("No hosts were supplied.")
        return
    name = get_input("Output name", default="cdn_lookup")
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    sorted_path = CDN_LOOKUP_DIR / f"sorted_{name}_{stamp}.txt"
    detailed_path = CDN_LOOKUP_DIR / f"detailed_{name}_{stamp}.txt"
    rows, details = [], []
    print("\nCDN                         IP                  SNI")
    print("-" * 72)
    for host in hosts:
        try:
            scanner = HostScanner(host, "https", ["GET"])
            cdn, ips, headers = _provider(scanner)
            ip_text = ", ".join(ips) if ips else "unresolved"
            print(f"{cdn:<28} {ip_text:<19} {host}")
            rows.append(host)
            details.append(f"SNI: {host}\nCDN: {cdn}\nIP: {ip_text}\nHeaders: {headers}\n")
        except Exception as exc:
            details.append(f"SNI: {host}\nCDN: error\nIP: unresolved\nError: {exc}\n")
    sorted_path.write_text("\n".join(rows) + ("\n" if rows else ""), encoding="utf-8")
    detailed_path.write_text("\n".join(details), encoding="utf-8")
    print(f"\nSorted SNI file: {sorted_path}")
    print(f"Detailed CDN file: {detailed_path}")
