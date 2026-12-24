#!/usr/bin/env python3
"""Simple TCP connect scanner. Only scan machines you own or have permission to test."""

import argparse
import socket
import sys
from datetime import datetime


def parse_ports(text):
    """Turn '80' or '50-84' into a range of ports."""
    start, _, end = text.partition("-")
    try:
        first, last = int(start), int(end or start)
    except ValueError:
        raise argparse.ArgumentTypeError("use a port or a range, e.g. 80 or 50-84")
    if not 1 <= first <= last <= 65535:
        raise argparse.ArgumentTypeError("ports must be between 1 and 65535, lowest first")
    return range(first, last + 1)


def is_open(target, port, timeout):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((target, port)) == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", help="IP address or hostname to scan")
    parser.add_argument("-p", "--ports", type=parse_ports, default=range(50, 85),
                        help="port or range (default: 50-84)")
    parser.add_argument("-t", "--timeout", type=float, default=1,
                        help="seconds to wait per port (default: 1)")
    args = parser.parse_args()

    try:
        target = socket.gethostbyname(args.host)
    except socket.gaierror:
        sys.exit(f"Could not resolve hostname: {args.host}")

    print("-" * 50)
    print(f"Target:  {target}")
    print(f"Started: {datetime.now():%Y-%m-%d %H:%M:%S}")
    print("-" * 50)

    found = 0
    try:
        for port in args.ports:
            if is_open(target, port, args.timeout):
                print(f"Port {port} is open")
                found += 1
    except KeyboardInterrupt:
        sys.exit("\nStopped")
    except OSError as error:
        sys.exit(f"Scan failed: {error}")
    print(f"Done. {found} open port(s) in {len(args.ports)} scanned.")


if __name__ == "__main__":
    main()
