# NexaTech Network & Security Lab (Lite Edition)

A hands-on networking and security lab simulating a fictional small business (**NexaTech Solutions**), covering Cisco Packet Tracer network engineering, Linux server administration & hardening (Ubuntu 24.04.5 LTS), network traffic analysis (`tcpdump` / Wireshark), and automated Python log analysis.

> **Note:** This is a learning lab, not a production environment. Cisco Packet Tracer and the Ubuntu dual-boot environment are operated separately without virtual machines.

---

## Project Modules & Status

| No | Module | Scope | Status |
| :-: | :----- | :---- | :----- |
| 1 | **Network Engineering** | 5 VLANs, `/24` subnetting, Router-on-a-Stick, DHCP, DNS/HTTP, Extended ACL | **Completed (6/6 PASS)** |
| 2 | **Linux Administration & Hardening** | RBAC directory isolation, SSH hardening, UFW firewall & rate-limiting, audit script | **Completed (5/5 PASS)** |
| 3 | **Network Traffic Analysis** | Packet capture (`tcpdump` / Wireshark) on TCP ports 22 & 80 (`nexatech-traffic.pcap`) | **Completed** |
| 4 | **Python Log Analyzer** | Automated script parsing SSH (`journalctl`) and Nginx logs for anomalies | **Completed** |

---

## Module 1 — Network Engineering (Cisco Packet Tracer)

Built in **Cisco Packet Tracer** using a **Router-on-a-Stick** design with 1 Router (**Cisco 2911 — `R1`**), 1 Managed Switch (**Cisco 2960-24TT — `SW1`**), 1 internal Server (**`Server-NexaTech`** on VLAN 40), and 4 client endpoints (`PC-Mgmt`, `PC-Dev`, `PC-NetIT`, `Laptop-Guest`).

![NexaTech Solutions Logical Topology](assets/diagrams/topology-logical.jpg)

### Implemented Features

- **5-VLAN Segmentation (`/24`):** Management (10), Developer (20), Network & IT (30), Server (40), and Guest (50).
- **802.1Q Trunking & Inter-VLAN Routing:** Trunk link between `R1 G0/0` and `SW1 Fa0/1` with subinterfaces `G0/0.10`–`G0/0.50` serving as default gateways (`.1`).
- **Router-Based DHCP (`R1`):** Automatic IP allocation in the `.100–.199` range for VLANs 10, 20, 30, and 50, pointing DNS to `192.168.40.10`.
- **Internal Services (`Server-NexaTech` — `192.168.40.10`):** Internal DNS and HTTP server hosting `portal.nexatech.local`.
- **Guest VLAN Isolation (`ACL_GUEST_IN`):** Inbound Extended ACL on `G0/0.50` permitting DHCP and DNS while blocking all traffic from VLAN 50 to internal VLANs (`192.168.10.0/24` – `192.168.40.0/24`).

---

## Module 2 — Linux Administration & Hardening (Ubuntu 24.04.5 LTS)

- **Role-Based Access Control (RBAC):** Department-level directory isolation (`/opt/nexatech/dev-app` for `nexa_dev` and `/opt/nexatech/net-configs` for `nexa_netit`) enforced with `chmod 770`. Cross-department access is denied (`Permission denied`).
- **SSH Hardening ([99-nexatech-hardening.conf](linux/configs/99-nexatech-hardening.conf)):** Disabled root login (`PermitRootLogin no`), empty passwords, and X11 forwarding; limited authentication tries (`MaxAuthTries 3`, `LoginGraceTime 30`); enforced user allowlist (`AllowUsers r18 andi_netit`).
- **Host Firewall (UFW):** Default `deny incoming` policy, rate-limiting on `22/tcp` (`LIMIT IN`) to mitigate brute-force attempts, and `80/tcp` (`ALLOW IN`) for Nginx.
- **Automated Security Audit ([security-audit.sh](linux/scripts/security-audit.sh)):** Consolidates RBAC permissions, SSH hardening status, UFW rules, listening TCP/UDP ports, and recent SSH authentication logs into a single report.

---

## Modules 3 & 4 — Traffic Analysis & Python Log Analyzer

- **Packet Capture ([nexatech-traffic.pcap](analysis/captures/nexatech-traffic.pcap)):** Captured TCP port 22 and 80 traffic using `tcpdump`, demonstrating TCP 3-way handshakes, normal HTTP requests (`200 OK`), and unauthorized path probing (`/admin-secret`).
- **Automated Log Analyzer ([log_analyzer.py](analysis/scripts/log_analyzer.py)):** Parses `journalctl -u ssh` and `/var/log/nginx/access.log` to flag unauthorized SSH login attempts (`[ALERT]`) and HTTP 4xx directory reconnaissance (`[WARN]`).
- **Sample Output ([log-analysis-report.txt](analysis/log-analysis-report.txt)):** Recorded 6 denied SSH attempts for `root` and 6 for `budi_dev` from `127.0.0.1`, plus 2 `GET /admin-secret` (HTTP 404) reconnaissance probes.

---

## Documentation & Validation Artifacts

| Category | File | Description |
| :------- | :--- | :---------- |
| Final Security Report | [reports/final-security-report.md](reports/final-security-report.md) | Executive summary, full validation findings, and hardening recommendations |
| Architecture & ACL | [docs/architecture.md](docs/architecture.md) | Simulated device inventory and inter-VLAN ACL policy matrix |
| IP Addressing Plan | [network/addressing/ip-plan.md](network/addressing/ip-plan.md) | 5-VLAN subnet table, gateways, static ranges, and DHCP pools |
| Packet Tracer File | [network/topology/nexatech-lab.pkt](network/topology/nexatech-lab.pkt) | Cisco Packet Tracer lab simulation file |
| Router Config (`R1`) | [network/configurations/r1-running-config.txt](network/configurations/r1-running-config.txt) | Cisco 2911 running configuration (subinterfaces, DHCP, ACL) |
| Switch Config (`SW1`) | [network/configurations/sw1-running-config.txt](network/configurations/sw1-running-config.txt) | Cisco 2960 running configuration (`Fa0/1` trunk, access ports) |
| Network Test Results | [tests/network-test-results.md](tests/network-test-results.md) | Validation results for 6 network test scenarios (`T-01`–`T-06`, PASS) |
| Linux Hardening Results | [tests/linux-hardening-results.md](tests/linux-hardening-results.md) | Validation results for 5 Linux hardening tests (`L-01`–`L-05`, PASS) |
| SSH Hardening Config | [linux/configs/99-nexatech-hardening.conf](linux/configs/99-nexatech-hardening.conf) | OpenSSH drop-in hardening configuration |
| Linux Audit Script | [linux/scripts/security-audit.sh](linux/scripts/security-audit.sh) | Automated baseline security audit script |
| Packet Capture | [analysis/captures/nexatech-traffic.pcap](analysis/captures/nexatech-traffic.pcap) | `tcpdump` packet capture of SSH and HTTP traffic |
| Log Analyzer Script | [analysis/scripts/log_analyzer.py](analysis/scripts/log_analyzer.py) | Python script for SSH & Nginx anomaly detection |
| Log Analysis Report | [analysis/log-analysis-report.txt](analysis/log-analysis-report.txt) | Generated security alert report from `log_analyzer.py` |

### Validation Screenshots

- **Routing & DNS (`T-03`, `T-04`):** [01-routing-dns-pass.png](assets/screenshots/01-routing-dns-pass.png)
- **Internal HTTP Portal (`T-05`):** [02-http-portal-pass.png](assets/screenshots/02-http-portal-pass.png)
- **Guest Isolation via ACL (`T-06`):** [03-acl-guest-denied.png](assets/screenshots/03-acl-guest-denied.png)
- **Linux SSH Hardening & UFW (`L-03`, `L-04`):** [04-linux-ssh-ufw.png](assets/screenshots/04-linux-ssh-ufw.png)
- **Linux Security Audit Script (`L-05`):** [05-linux-audit-script.png](assets/screenshots/05-linux-audit-script.png), [06-linux-audit-script.png](assets/screenshots/06-linux-audit-script.png), [07-linux-audit-script.png](assets/screenshots/07-linux-audit-script.png)
- **Python Log Analyzer Output:** [08-log-analyzer.png](assets/screenshots/08-log-analyzer.png)

---

## Repository Structure

```text
NexaTech-Network-Security-Lab/
├── LICENSE
├── README.md
├── docs/
│   └── architecture.md                        # Network architecture & ACL policy matrix
├── network/
│   ├── addressing/
│   │   └── ip-plan.md                         # 5-VLAN IP addressing plan (/24)
│   ├── configurations/
│   │   ├── r1-running-config.txt              # Router R1 running-config
│   │   └── sw1-running-config.txt             # Switch SW1 running-config
│   └── topology/
│       └── nexatech-lab.pkt                   # Cisco Packet Tracer simulation
├── linux/
│   ├── configs/
│   │   └── 99-nexatech-hardening.conf         # OpenSSH hardening drop-in config
│   └── scripts/
│       └── security-audit.sh                  # Automated Linux security audit script
├── analysis/
│   ├── captures/
│   │   └── nexatech-traffic.pcap              # Captured SSH & HTTP packet trace
│   ├── scripts/
│   │   └── log_analyzer.py                    # Python SSH & Nginx log anomaly detector
│   └── log-analysis-report.txt                # Sample log analyzer output
├── tests/
│   ├── network-test-results.md                # Network validation results (T-01 to T-06)
│   └── linux-hardening-results.md             # Linux validation results (L-01 to L-05)
├── reports/
│   └── final-security-report.md               # Consolidated final security report
└── assets/
    ├── diagrams/
    │   └── topology-logical.jpg               # Logical network topology diagram
    └── screenshots/
        ├── 01-routing-dns-pass.png
        ├── 02-http-portal-pass.png
        ├── 03-acl-guest-denied.png
        ├── 04-linux-ssh-ufw.png
        ├── 05-linux-audit-script.png
        ├── 06-linux-audit-script.png
        ├── 07-linux-audit-script.png
        └── 08-log-analyzer.png
```

---

## How to Run & Verify

### 1. Network Simulation (Module 1)
1. Open [network/topology/nexatech-lab.pkt](network/topology/nexatech-lab.pkt) in **Cisco Packet Tracer**.
2. Wait for all switch link lights to turn green (STP convergence), then verify that each client receives an IP address via DHCP (`192.168.x.100`).
3. Verify connectivity following [tests/network-test-results.md](tests/network-test-results.md):
   - From `PC-Mgmt`, run `ping portal.nexatech.local` and open `http://portal.nexatech.local` in the Web Browser.
   - From `Laptop-Guest`, run `ping 192.168.40.10` and `ping 192.168.10.100` to confirm `ACL_GUEST_IN` blocks internal access.

### 2. Linux Security Audit (Module 2)
```bash
chmod +x linux/scripts/security-audit.sh
./linux/scripts/security-audit.sh
```

### 3. Traffic & Log Analysis (Modules 3 & 4)
- Open [analysis/captures/nexatech-traffic.pcap](analysis/captures/nexatech-traffic.pcap) in **Wireshark** (or inspect with `tcpdump -r analysis/captures/nexatech-traffic.pcap`).
- Run the Python log analyzer on an Ubuntu host with SSH and Nginx logs:
  ```bash
  sudo python3 analysis/scripts/log_analyzer.py
  ```
