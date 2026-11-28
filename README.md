# Uniuyo GIS Laboratory Network Architecture & IPAM Plan

Three-tier **Core / Distribution / Access** campus laboratory network architecture, VLAN segmentation specification, and automated Python **IPAM/CIDR validator** engineered for a **40-workstation + Central Server** Geographic Information System (GIS) laboratory at the Geomatics Department, University of Uyo (NUC accreditation preparation).

---

## Hierarchical 3-Tier Topology

```mermaid
flowchart TD
    SRV[Central GIS Application & Spatial Data Server] --> CORE[Core Layer - High-Speed L3 Switch]
    CORE --> DIST1[Distribution Switch A - Redundant Link]
    CORE --> DIST2[Distribution Switch B - Load Balanced]
    DIST1 --> ACC1[Access Switch 1 - 24P PoE / Workstations 1-20]
    DIST2 --> ACC2[Access Switch 2 - 24P PoE / Workstations 21-40 + Instructor QoS]
    DIST1 --> AP[Secure Wireless Access Points - WPA3 / 802.1X]
```

## Repository Contents

| Path | Description |
| :--- | :--- |
| [docs/network-design.md](docs/network-design.md) | Layer-by-layer architecture specification covering Core, Distribution, Access, Wireless, and Instructor QoS prioritization |
| [docs/Uniuyo-GIS-Lab-Network-Design.pdf](docs/Uniuyo-GIS-Lab-Network-Design.pdf) | Original topology diagram PDF preserved for accreditation reference |
| [network/vlan-ipam.json](network/vlan-ipam.json) | Segmented RFC 1918 VLAN and subnet allocation covering Server Core, Instructor Priority, 40+ Student Workstations, Wireless, and Out-of-Band Management |
| [scripts/validate_ipam.py](scripts/validate_ipam.py) | Python 3 CLI (`ipaddress` stdlib) checking CIDR syntax, overlap isolation, gateway validity, and minimum host capacity |
| [tests/test_validate_ipam.py](tests/test_validate_ipam.py) | Unit tests verifying overlap rejection, capacity checks, and Markdown reporting |

---

## Usage

Validate VLANs and print the subnet allocation table:

```bash
python3 scripts/validate_ipam.py --input network/vlan-ipam.json
```

Run tests:

```bash
python3 -m unittest discover -s tests -p "test_*.py"
```
