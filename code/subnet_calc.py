#!/usr/bin/env python3
"""Educational IP network calculator using Python's standard library."""
import argparse
import ipaddress


def describe(value: str) -> str:
    network = ipaddress.ip_network(value, strict=False)
    lines = [
        f"Input address: {value}",
        f"Network:       {network}",
        f"Prefix length: /{network.prefixlen}",
        f"Netmask:       {network.netmask}",
    ]
    if network.version == 4:
        lines.extend([
            f"Broadcast:     {network.broadcast_address}",
            f"Total addresses: {network.num_addresses}",
        ])
        if network.prefixlen <= 30:
            lines.append(f"Conventional usable range: {network.network_address + 1} – {network.broadcast_address - 1}")
            lines.append(f"Conventional usable hosts: {max(network.num_addresses - 2, 0)}")
        else:
            lines.append("/31 and /32 are special cases; see RFC 3021 and host-route behavior.")
    else:
        lines.extend([
            f"Network address: {network.network_address}",
            "IPv6 has no broadcast address; host usability depends on the link and allocation plan.",
        ])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Explain the network containing an IPv4 or IPv6 address.")
    parser.add_argument("network", help="Address with prefix, e.g. 192.0.2.77/26 or 2001:db8::123/64")
    args = parser.parse_args()
    try:
        print(describe(args.network))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
