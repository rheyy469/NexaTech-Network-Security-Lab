# NexaTech Network & Security Lab (Lite Edition)

A hands-on networking and security lab simulating a fictional small business (**NexaTech Solutions**), covering Cisco Packet Tracer network engineering, Linux administration & hardening (Ubuntu dual-boot), network traffic analysis (Wireshark), and basic Python log analysis.

> **Note:** This is a learning lab, not a production environment. Cisco Packet Tracer and the Ubuntu dual-boot environment are operated separately without virtual machines.

---

## Project Modules & Status

| No | Module                         | Scope                                                                      | Status               |
| :-: | :----------------------------- | :------------------------------------------------------------------------- | :------------------- |
|  1  | **Network Engineering**        | 5 VLANs, `/24` subnetting, Router-on-a-Stick, DHCP, DNS/HTTP, Extended ACL | **Completed (6/6)**  |
|  2  | **Linux Administration & Sec** | Users/permissions, local SSH, UFW firewall, services, & system logs        | *Planned*            |
|  3  | **Network Traffic Analysis**   | Protocol analysis (DNS, TCP handshake, etc.) using Wireshark               | *Planned*            |
|  4  | **Python Log Analyzer**        | Script to parse and summarize synthetic log samples                        | *Planned*            |

---

## Network Topology (Module 1)

Built in **Cisco Packet Tracer** using a **Router-on-a-Stick** design with 1 Router (**Cisco 2911 — `R1`**), 1 Managed Switch (**Cisco 2960-24TT — `SW1`**), 1 internal Server (**`Server-NexaTech`** on VLAN 40), and 4 client endpoints (`PC-Mgmt`, `PC-Dev`, `PC-NetIT`, `Laptop-Guest`).

![NexaTech Solutions Logical Topology](assets/diagrams/topology-logical.jpg)

### Implemented Features

- **5-VLAN Segmentation (`/24`):** Management (10), Developer (20), Network & IT (30), Server (40), and Guest (50).
- **802.1Q Trunking & Inter-VLAN Routing:** Trunk link between `R1 G0/0` and `SW1 Fa0/1` with subinterfaces `G0/0.10`–`G0/0.50` serving as default gateways (`.1`).
- **Router-Based DHCP (`R1`):** Automatic IP allocation in the `.100–.199` range for VLANs 10, 20, 30, and 50, pointing DNS to `192.168.40.10`.
- **Internal Services (`Server-NexaTech` — `192.168.40.10`):** Internal DNS and HTTP server hosting `portal.nexatech.local`.
- **Guest VLAN Isolation (`ACL_GUEST_IN`):** Inbound Extended ACL on `G0/0.50` permitting DHCP and DNS while blocking all traffic from VLAN 50 to internal VLANs (`192.168.10.0/24` – `192.168.40.0/24`).

---

## Documentation & Validation Artifacts

| Category              | File                                                                                          | Description                                                     |
| :-------------------- | :-------------------------------------------------------------------------------------------- | :-------------------------------------------------------------- |
| Architecture & ACL    | [docs/architecture.md](docs/architecture.md)                                                  | Simulated devices inventory and inter-VLAN access policy matrix |
| IP Addressing Plan    | [network/addressing/ip-plan.md](network/addressing/ip-plan.md)                                | 5-VLAN subnet table, gateways, static ranges, and DHCP pools    |
| Packet Tracer File    | [network/topology/nexatech-lab.pkt](network/topology/nexatech-lab.pkt)                        | Cisco Packet Tracer lab simulation file                         |
| Router Config (`R1`)  | [network/configurations/r1-running-config.txt](network/configurations/r1-running-config.txt)  | Cisco 2911 running configuration (subinterfaces, DHCP, ACL)     |
| Switch Config (`SW1`) | [network/configurations/sw1-running-config.txt](network/configurations/sw1-running-config.txt)| Cisco 2960 running configuration (`Fa0/1` trunk, access ports)  |
| Test Results          | [tests/network-test-results.md](tests/network-test-results.md)                                | Validation results for 6 test scenarios (`T-01` – `T-06`, PASS) |

### Validation Screenshots

- **Routing & DNS (`T-03`, `T-04`):** [01-routing-dns-pass.png](assets/screenshots/01-routing-dns-pass.png)
- **Internal HTTP Portal (`T-05`):** [02-http-portal-pass.png](assets/screenshots/02-http-portal-pass.png)
- **Guest Isolation via ACL (`T-06`):** [03-acl-guest-denied.png](assets/screenshots/03-acl-guest-denied.png)

---

## Repository Structure

```text
nexatech-network-security-lab/
├── README.md
├── docs/
│   └── architecture.md                  # Network architecture & ACL matrix
├── network/
│   ├── addressing/
│   │   └── ip-plan.md                   # 5-VLAN IP addressing plan (/24)
│   ├── configurations/
│   │   ├── r1-running-config.txt        # Router R1 running-config
│   │   └── sw1-running-config.txt       # Switch SW1 running-config
│   └── topology/
│       └── nexatech-lab.pkt             # Cisco Packet Tracer simulation
├── tests/
│   └── network-test-results.md          # Test validation results (T-01 to T-06)
├── assets/
│   ├── diagrams/
│   │   └── topology-logical.jpg         # Logical network topology diagram
│   └── screenshots/
│       ├── 01-routing-dns-pass.png
│       ├── 02-http-portal-pass.png
│       └── 03-acl-guest-denied.png
├── linux/                               # (Module 2 - Planned)
│   ├── administration/
│   └── hardening/
├── analysis/                            # (Modules 3 & 4 - Planned)
│   ├── wireshark/
│   └── python/
└── reports/                             # Final lab reports
```

---

## How to Run the Simulation (Module 1)

1. Open [network/topology/nexatech-lab.pkt](network/topology/nexatech-lab.pkt) in **Cisco Packet Tracer**.
2. Wait for all switch link lights to turn green (STP convergence), then verify that each client receives an IP address via DHCP (`192.168.x.100`).
3. Verify connectivity following the test cases in [tests/network-test-results.md](tests/network-test-results.md):
   - From `PC-Mgmt`, run `ping portal.nexatech.local` and open `http://portal.nexatech.local` in the Web Browser.
   - From `Laptop-Guest`, run `ping 192.168.40.10` and `ping 192.168.10.100` to confirm `ACL_GUEST_IN` blocks internal access.
