# Network Architecture & Access Policy — NexaTech Solutions

This document describes the simulated devices and Access Control List (ACL) policy for the **Router-on-a-Stick** topology in **NexaTech Network & Security Lab (Lite Edition)** using Cisco Packet Tracer.

```text
                        [ R1 - Router ]
               (Subinterfaces G0/0.10 .. G0/0.50)
                               |
                         802.1Q Trunk
                           (G0/0 - G0/1)
                               |
                    [ SW1 - Managed Switch ]
       +-----------+-----------+-----------+-----------+
       |           |           |           |           |
   VLAN 10     VLAN 20     VLAN 30     VLAN 40     VLAN 50
  Management  Developer   Network/IT    Server      Guest
   (PC-MGT)    (PC-DEV)    (PC-NET)   (SRV-CORE)  (PC-GUEST)
```

---

## 1. Simulated Device Inventory

| Device     | Type (Packet Tracer)  | VLAN        | Port / Interface             | IP Address                   | Role                                        |
| :--------- | :-------------------- | :---------- | :--------------------------- | :--------------------------- | :------------------------------------------ |
| `R1`       | Router (2911 / 4321)  | 10–50       | `G0/0` (`G0/0.10`–`G0/0.50`) | `192.168.x.1/24`             | Inter-VLAN routing, DHCP, & ACL             |
| `SW1`      | Managed Switch (2960) | 10 + Trunk  | `G0/1` (Trunk), `Fa0/1–24`   | `192.168.10.2/24` (SVI)      | 5-VLAN segmentation & 802.1Q trunk to `R1`  |
| `SRV-CORE` | Server-PT             | 40 (Server) | `Fa0/4` (Access)             | `192.168.40.10/24` (Static)  | Internal services server (Web, DNS, DHCP)   |
| `PC-MGT`   | PC-PT                 | 10 (Mgmt)   | `Fa0/1` (Access)             | DHCP (`192.168.10.100–.199`) | Management team workstation                 |
| `PC-DEV`   | PC-PT                 | 20 (Dev)    | `Fa0/2` (Access)             | DHCP (`192.168.20.100–.199`) | Developer team workstation                  |
| `PC-NET`   | PC-PT                 | 30 (Net/IT) | `Fa0/3` (Access)             | DHCP (`192.168.30.100–.199`) | Network & IT administrator workstation      |
| `PC-GUEST` | PC-PT                 | 50 (Guest)  | `Fa0/5` (Access)             | DHCP (`192.168.50.100–.199`) | Guest device (isolated network access)      |

> For full subnet, gateway, and IP range details, see [ip-plan.md](../network/addressing/ip-plan.md).

---

## 2. Inter-VLAN Access Policy (ACL Policy Matrix)

The following rules are enforced on **Router (`R1`)** to restrict inter-VLAN communication in accordance with the principle of *least privilege*:

| Source                   | Destination                  | Action    | Services / Protocols      | Notes                                                   |
| :----------------------- | :--------------------------- | :-------: | :------------------------ | :------------------------------------------------------ |
| **VLAN 30** (Network/IT) | All VLANs (`10–50`)          | **ALLOW** | All (SSH, ICMP, Web)      | Full access for administration & troubleshooting        |
| **VLAN 10** (Management) | VLAN 40 (Server)             | **ALLOW** | HTTP, HTTPS, DNS, ICMP    | Access to internal company services                     |
| **VLAN 10** (Management) | VLAN 20 (Developer)          | **DENY**  | All                       | Inter-department segmentation                           |
| **VLAN 10** (Management) | VLAN 50 (Guest)              | **DENY**  | All                       | Prevents interaction with the guest network             |
| **VLAN 20** (Developer)  | VLAN 40 (Server)             | **ALLOW** | HTTP, HTTPS, DNS, SSH     | Access to application servers & internal services       |
| **VLAN 20** (Developer)  | VLAN 10 (Management)         | **DENY**  | All                       | Protects the management network                         |
| **VLAN 20** (Developer)  | VLAN 50 (Guest)              | **DENY**  | All                       | Prevents interaction with the guest network             |
| **VLAN 40** (Server)     | VLAN 10, 20, 30 (Internal)   | **ALLOW** | Return (*Established*)    | Responds to permitted internal client requests          |
| **VLAN 40** (Server)     | VLAN 50 (Guest)              | **DENY**  | All                       | Servers must not be accessed by or initiate to Guest    |
| **VLAN 50** (Guest)      | VLAN 10, 20, 30, 40          | **DENY**  | All (`192.168.10–40.x`)   | **Guest Isolation:** blocked from all internal networks |
| **VLAN 50** (Guest)      | External / Internet          | **ALLOW** | HTTP, HTTPS, DNS          | Outbound access to public networks only (if available)  |

---

## Key Concepts

- **Inter-VLAN Routing:** The process of routing traffic between devices in different VLANs through a router (by default, devices in separate VLANs cannot communicate directly).
- **Router-on-a-Stick:** An *inter-VLAN routing* technique that uses a single physical cable between the Switch and Router. One physical router port is split into multiple logical *subinterfaces* (`G0/0.10`–`G0/0.50`), each acting as the default gateway for its respective VLAN.
- **802.1Q Trunk:** A switch-to-router link configuration allowing a single physical cable to carry traffic for multiple VLANs simultaneously by tagging each Ethernet frame with its VLAN ID.
- **ACL (Access Control List):** A set of *Permit* and *Deny* rules applied on a router to filter inter-VLAN traffic—such as blocking VLAN 50 (Guest) from reaching internal networks.
