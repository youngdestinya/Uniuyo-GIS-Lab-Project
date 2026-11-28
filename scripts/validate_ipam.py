#!/usr/bin/env python3
"""Validate GIS Lab VLAN & IPv4 IPAM subnet definitions."""

import argparse
import ipaddress
import json
from pathlib import Path
from typing import Any, Dict, List


def validate_ipam(config: Dict[str, Any]) -> Dict[str, Any]:
    """Verify non-overlapping subnets, valid gateways, and host capacities."""
    vlans: List[Dict[str, Any]] = config.get("vlans", [])
    if not vlans:
        raise ValueError("IPAM config contains no VLAN definitions.")

    parsed: List[Dict[str, Any]] = []
    seen_vlan_ids = set()
    networks: List[ipaddress.IPv4Network] = []

    for entry in vlans:
        vlan_id = int(entry["vlan_id"])
        if vlan_id in seen_vlan_ids:
            raise ValueError(f"Duplicate VLAN ID: {vlan_id}")
        seen_vlan_ids.add(vlan_id)

        net = ipaddress.IPv4Network(entry["cidr"], strict=True)
        for existing in networks:
            if net.overlaps(existing):
                raise ValueError(f"Subnet overlap detected between {net} and {existing}")
        networks.append(net)

        gw = ipaddress.IPv4Address(entry["gateway"])
        if gw not in net or gw == net.network_address or gw == net.broadcast_address:
            raise ValueError(f"Invalid gateway {gw} for subnet {net}")

        usable_hosts = max(0, net.num_addresses - 2)
        required_hosts = int(entry["required_hosts"])
        if usable_hosts < required_hosts:
            raise ValueError(
                f"VLAN {vlan_id} ({net}) has {usable_hosts} usable IPs, below required {required_hosts}"
            )

        parsed.append({
            "vlan_id": vlan_id,
            "name": entry["name"],
            "cidr": str(net),
            "gateway": str(gw),
            "usable_hosts": usable_hosts,
            "required_hosts": required_hosts,
            "qos": entry.get("qos", "Standard"),
        })

    parsed.sort(key=lambda item: item["vlan_id"])
    return {"site": config.get("site", "GIS Lab"), "vlan_count": len(parsed), "vlans": parsed}


def render_markdown(report: Dict[str, Any]) -> str:
    """Format validated IPAM plan as a Markdown table."""
    lines = [
        f"# IPAM Validation Report — {report['site']}",
        "",
        "| VLAN | Name | Subnet CIDR | Gateway | Usable IPs | Required Hosts | QoS Policy |",
        "| :---: | :--- | :--- | :--- | :---: | :---: | :--- |",
    ]
    for v in report["vlans"]:
        lines.append(
            f"| {v['vlan_id']} | {v['name']} | `{v['cidr']}` | `{v['gateway']}` | "
            f"{v['usable_hosts']} | {v['required_hosts']} | {v['qos']} |"
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate GIS Lab IPv4 VLAN & IPAM plan.")
    parser.add_argument("--input", required=True, help="Path to vlan-ipam.json")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()

    report = validate_ipam(json.loads(Path(args.input).read_text(encoding="utf-8")))
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(render_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
