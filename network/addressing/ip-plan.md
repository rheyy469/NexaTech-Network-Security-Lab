# IP Addressing Plan — NexaTech Solutions

This document defines the **5-VLAN** network segmentation plan for the **NexaTech Network & Security Lab (Lite Edition)** simulation in Cisco Packet Tracer.

---

## 1. VLAN & Subnet Allocation Table

All VLANs use a **`/24`** prefix (Subnet Mask `255.255.255.0`), providing **254 usable host addresses** (`.1` through `.254`) per VLAN.

| VLAN | VLAN Name    | Subnet            | Gateway        | Static IPs (`.2–.49`)  | DHCP Pool (`.100–.199`)       | Notes                             |
| :--: | :----------- | :---------------- | :------------- | :--------------------- | :---------------------------- | :-------------------------------- |
|  10  | Management   | `192.168.10.0/24` | `192.168.10.1` | `192.168.10.2 – .49`   | `192.168.10.100 – .199`       | Management & Switch SVI           |
|  20  | Developer    | `192.168.20.0/24` | `192.168.20.1` | `192.168.20.2 – .49`   | `192.168.20.100 – .199`       | Development team & workstations   |
|  30  | Network & IT | `192.168.30.0/24` | `192.168.30.1` | `192.168.30.2 – .49`   | `192.168.30.100 – .199`       | Network admins & IT support       |
|  40  | Server       | `192.168.40.0/24` | `192.168.40.1` | `192.168.40.2 – .49`   | *Not used (Static only)*      | Internal servers (Web/DNS/DHCP)   |
|  50  | Guest        | `192.168.50.0/24` | `192.168.50.1` | *Not used (DHCP only)* | `192.168.50.100 – .199`       | Guest access (isolated)           |

> **Note:** The Subnet Mask for all VLANs is `255.255.255.0`, and each VLAN's Broadcast Address is `192.168.<VLAN>.255`.

---

## 2. Host Address Range Convention per Subnet (`/24`)

| Last Octet      | Category   | Usage                                                |
| :-------------- | :--------- | :--------------------------------------------------- |
| `.0`            | Network ID | Network identifier (not assignable to hosts)         |
| `.1`            | Gateway    | Router subinterface (`G0/0.<VLAN>`)                  |
| `.2` – `.49`    | Static IPs | Switch management, servers, and infrastructure       |
| `.50` – `.99`   | Reserved   | Reserved for future static IP expansion              |
| `.100` – `.199` | DHCP Pool  | Automatic allocation for employee PCs & guest devices|
| `.200` – `.254` | Reserved   | Reserved for future special-purpose allocations      |
| `.255`          | Broadcast  | Network broadcast address (not assignable to hosts)  |

---

## 3. Core Device Static IP Allocations

| Device     | Interface / SVI | VLAN | IP Address      | Subnet Mask     | Gateway        | Role                    |
| :--------- | :-------------- | :--: | :-------------- | :-------------- | :------------- | :---------------------- |
| `R1`       | `G0/0.10`       |  10  | `192.168.10.1`  | `255.255.255.0` | —              | VLAN 10 Gateway         |
| `R1`       | `G0/0.20`       |  20  | `192.168.20.1`  | `255.255.255.0` | —              | VLAN 20 Gateway         |
| `R1`       | `G0/0.30`       |  30  | `192.168.30.1`  | `255.255.255.0` | —              | VLAN 30 Gateway         |
| `R1`       | `G0/0.40`       |  40  | `192.168.40.1`  | `255.255.255.0` | —              | VLAN 40 Gateway         |
| `R1`       | `G0/0.50`       |  50  | `192.168.50.1`  | `255.255.255.0` | —              | VLAN 50 Gateway         |
| `SW1`      | `Vlan10` (SVI)  |  10  | `192.168.10.2`  | `255.255.255.0` | `192.168.10.1` | Switch Management       |
| `SRV-CORE` | `FastEthernet0` |  40  | `192.168.40.10` | `255.255.255.0` | `192.168.40.1` | Web / DNS / DHCP Server |

---

## 4. Core Concepts Summary

- **VLAN (Virtual LAN):** Logically partitions a single physical switch into multiple isolated networks—similar to dividing one office building into five locked rooms so guests cannot enter the server room.
- **Subnet & `/24`:** An IP address block for each network. A `/24` prefix (`255.255.255.0`) provides 254 usable host addresses (`.1` through `.254`).
- **Gateway:** The "exit point" in each VLAN that allows devices to communicate with other VLANs. In this project, the gateway always uses the `.1` address (e.g., `192.168.10.1`).
- **DHCP vs. Static IP:** **DHCP** automatically assigns IP addresses to employee and guest devices (`.100`–`.199`). **Static IPs** are manually configured so their addresses never change—essential for servers and network infrastructure (`.2`–`.49`).
