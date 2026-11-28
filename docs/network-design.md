# University of Uyo — Geomatics GIS Laboratory Network Design

## 1. Objective

Deliver a fault-tolerant, high-throughput local area network supporting **40 student GIS workstations**, an **instructor teaching station**, and a **central spatial database/application server** for faculty demonstrations and independent student practicals aligned with **National Universities Commission (NUC)** accreditation requirements.

## 2. Layered Network Architecture

- **Core Layer:** High-speed Layer-3 switching fabric connecting the central GIS spatial server and inter-VLAN routing gateway via aggregated 10GbE uplinks.
- **Distribution Layer:** Redundant distribution switches implementing LACP link aggregation and Rapid Spanning Tree (RSTP) for deterministic failover and traffic load balancing.
- **Access Layer:** Managed access switches serving the **40 wired student workstations** plus dedicated **Quality of Service (QoS / DSCP)** prioritization for the lecturer station during live monitoring and course delivery.
- **Wireless Layer:** Enterprise dual-band access points uplinked to the distribution tier on a segmented wireless VLAN (`VLAN 40`), isolating mobile/BYOD traffic from the lab workstation and server segments.

## 3. Quality of Service & Security Segmentation

- Separate VLANs for **Core Servers (`VLAN 10`)**, **Faculty/Instructor (`VLAN 20`)**, **Student Workstations (`VLAN 30`)**, **Lab Wireless (`VLAN 40`)**, and **Switch Management (`VLAN 99`)**.
- Port security (`sticky MAC limits`) and DHCP snooping at the Access layer to prevent rogue device bridging during practical exams.
