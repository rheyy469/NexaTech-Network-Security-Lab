# Network Testing & Validation Results

Pengujian dilakukan pada topologi simulasi Cisco Packet Tracer (`network/topology/nexatech-lab.pkt`) menggunakan skema Router-on-a-Stick (Cisco 2911 & Cisco 2960-24TT).

| Test ID | Skenario Pengujian | Perangkat Uji | Hasil yang Diharapkan | Hasil Aktual | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T-01** | Segmentasi VLAN & Trunking 802.1Q | `SW1` (`show vlan brief`) | VLAN 10, 20, 30, 40, 50 aktif pada port `Fa0/2`–`Fa0/6`, `Fa0/1` sebagai trunk | Semua VLAN aktif di port masing-masing | **PASS** |
| **T-02** | Pemberian IP Otomatis (DHCP) | `PC-Mgmt`, `PC-Dev`, `PC-NetIT`, `Laptop-Guest` | Mendapat IP rentang `.100–.199`, Gateway `.1`, DNS `192.168.40.10` | Seluruh klien menerima IP DHCP sesuai VLAN (`192.168.x.100`) | **PASS** |
| **T-03** | Inter-VLAN Routing | `PC-Mgmt` → `Server-NexaTech` | `ping 192.168.40.10` berhasil (Reply) | Reply 0% packet loss | **PASS** |
| **T-04** | Resolusi Nama Domain (DNS) | `PC-Mgmt` → `portal.nexatech.local` | Domain teresolusi ke `192.168.40.10` | `ping portal.nexatech.local` reply dari `192.168.40.10` | **PASS** |
| **T-05** | Akses Layanan Web Internal (HTTP) | `PC-Mgmt` (Web Browser) | Halaman `http://portal.nexatech.local` dapat dibuka | Halaman web tampil normal | **PASS** |
| **T-06** | Isolasi Guest VLAN (Extended ACL) | `Laptop-Guest` → VLAN 10 & VLAN 40 | Akses ke jaringan internal ditolak (`Destination host unreachable`) | `ping 192.168.40.10` dan `192.168.10.100` diblokir oleh `R1` (`192.168.50.1`) | **PASS** |