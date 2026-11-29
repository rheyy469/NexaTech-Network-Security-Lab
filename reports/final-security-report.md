# NexaTech Network & Linux Security Lab — Final Security Report

**Author:** Rhanendra Pradipta  
**Date:** November 29, 2026  
**Environment:** Cisco Packet Tracer 9.0.1 (Cisco 2911 & 2960-24TT) & Ubuntu 24.04.5 LTS  

---

## 1. Executive Summary
This project builds and secures the network infrastructure and Linux server environment for the fictional small business case study **NexaTech Solutions**. Security controls follow a layered (*Defense in Depth*) approach spanning Layer 2/Layer 3 network segmentation, traffic filtering with an *Extended ACL*, Linux OS hardening (*RBAC, SSH Hardening, UFW*), packet-level traffic inspection, and automated log anomaly detection using Python.

## 2. Implementation & Validation Results

### A. Network Security (Cisco Packet Tracer)
* **VLAN Segmentation (802.1Q):** The network is segmented into 5 VLANs (`10 Management`, `20 Developer`, `30 Network_IT`, `40 Server`, `50 Guest`) using a *Router-on-a-Stick* architecture.
* **Network Services:** Automated DHCP pools (`192.168.x.100–199`) hosted on `R1`, along with internal DNS (`portal.nexatech.local`) and HTTP services on `Server-NexaTech` (`192.168.40.10`).
* **Guest Isolation (Extended ACL `ACL_GUEST_IN`):** Blocks all traffic from VLAN 50 to internal networks (`VLAN 10–40`) while permitting essential DHCP and DNS services.
* **Test Status:** 6/6 test cases (`T-01` through `T-06`) passed (**PASS**), documented in `tests/network-test-results.md`.

### B. Linux Server Administration & Hardening (Ubuntu 24.04.5 LTS)
* **Role-Based Access Control (RBAC):** Department-level directory isolation (`/opt/nexatech/dev-app` owned by `nexa_dev` and `/opt/nexatech/net-configs` owned by `nexa_netit`) with `chmod 770` permissions. Validation confirmed cross-department access is blocked (`Permission denied`).
* **SSH Hardening:** Disabled `root` login (`PermitRootLogin no`), restricted authentication attempts (`MaxAuthTries 3`), and enforced a user whitelist (`AllowUsers r18 andi_netit`).
* **Host Firewall (UFW):** Enforced a *default deny incoming* policy, rate-limiting on `22/tcp` to mitigate brute-force attacks, and allowed `80/tcp` for Nginx.
* **Automated Auditing:** The `linux/scripts/security-audit.sh` script successfully consolidated RBAC permissions, SSH hardening status, UFW rules, active listening ports, and authentication logs.

### C. Traffic Analysis & Anomaly Detection
* **Packet Capture (`tcpdump`):** Captured TCP port 22 and 80 traffic to `analysis/captures/nexatech-traffic.pcap`, demonstrating the *TCP 3-way handshake*, normal HTTP traffic (`200 OK`), and unauthorized path probing (`/admin-secret`).
* **Automated Log Detection (`analysis/scripts/log_analyzer.py`):**
  * **SSH Findings (`[ALERT]`):** Detected 6 unauthorized login attempts for `root` and 6 for `budi_dev` from `127.0.0.1` — all successfully blocked by the `AllowUsers` policy.
  * **Web Findings (`[WARN]`):** Detected 2 `GET /admin-secret` requests (HTTP 404) from `127.0.0.1`, indicating *directory reconnaissance*.

## 3. Further Hardening Recommendations
1. **SSH Key-Based Authentication:** Disable `PasswordAuthentication` completely once all administrators have migrated to SSH public/private key pairs.
2. **Web Encryption (HTTPS/TLS):** Configure SSL/TLS certificates on Nginx (port `443/tcp`) to encrypt internal web traffic.
3. **Automated Intrusion Prevention:** Deploy **Fail2Ban** to automatically ban offending IP addresses that trigger repeated HTTP 404 probes or SSH brute-force attempts.
