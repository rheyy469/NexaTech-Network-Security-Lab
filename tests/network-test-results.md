# Network Testing & Validation Results

Testing was performed on the Cisco Packet Tracer simulation topology (`network/topology/nexatech-lab.pkt`) using a Router-on-a-Stick design (Cisco 2911 & Cisco 2960-24TT).

| Test ID | Test Scenario | Test Device(s) | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T-01** | VLAN Segmentation & 802.1Q Trunking | `SW1` (`show vlan brief`) | VLANs 10, 20, 30, 40, and 50 active on ports `Fa0/2`–`Fa0/6`, with `Fa0/1` configured as trunk | All VLANs active on their assigned ports | **PASS** |
| **T-02** | Automatic IP Assignment (DHCP) | `PC-Mgmt`, `PC-Dev`, `PC-NetIT`, `Laptop-Guest` | Clients receive IPs in `.100–.199`, Gateway `.1`, DNS `192.168.40.10` | All clients received DHCP IPs matching their VLAN (`192.168.x.100`) | **PASS** |
| **T-03** | Inter-VLAN Routing | `PC-Mgmt` → `Server-NexaTech` | `ping 192.168.40.10` succeeds (Reply) | Reply received with 0% packet loss | **PASS** |
| **T-04** | Domain Name Resolution (DNS) | `PC-Mgmt` → `portal.nexatech.local` | Domain resolves to `192.168.40.10` | `ping portal.nexatech.local` replied from `192.168.40.10` | **PASS** |
| **T-05** | Internal Web Service Access (HTTP) | `PC-Mgmt` (Web Browser) | `http://portal.nexatech.local` loads properly | Web page rendered normally | **PASS** |
| **T-06** | Guest VLAN Isolation (Extended ACL) | `Laptop-Guest` → VLAN 10 & VLAN 40 | Access to internal networks denied (`Destination host unreachable`) | `ping 192.168.40.10` and `192.168.10.100` blocked by `R1` (`192.168.50.1`) | **PASS** |
