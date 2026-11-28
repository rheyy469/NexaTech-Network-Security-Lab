# NexaTech Network & Security Lab (Lite Edition)

Simulasi jaringan perusahaan kecil fiktif (**NexaTech Solutions**), latihan administrasi & *hardening* Linux (Ubuntu dual-boot), analisis traffic jaringan (Wireshark), dan *log analyzer* dasar (Python).

> **Catatan:** Ini adalah lab pembelajaran, bukan infrastruktur produksi. Lingkungan Cisco Packet Tracer dan Ubuntu dual-boot dijalankan secara terpisah tanpa VM.

---

## Status Modul Project

| No | Modul                           | Fokus Materi                                                                | Status            |
| :-: | :------------------------------ | :-------------------------------------------------------------------------- | :---------------- |
|  1  | **Network Engineering**         | 5 VLAN, subnetting `/24`, Router-on-a-Stick, DHCP, DNS/HTTP, & Extended ACL | **Selesai (6/6)** |
|  2  | **Linux Administration & Sec**  | User/permission, SSH lokal, UFW, service, & system logs di Ubuntu           | *Direncanakan*    |
|  3  | **Network Traffic Analysis**    | Analisis protokol (DNS, TCP handshake, dll.) menggunakan Wireshark          | *Direncanakan*    |
|  4  | **Python Log Analyzer**         | Script pembaca dan peringkas sampel log sintetis                            | *Direncanakan*    |

---

## Topologi Jaringan (Modul 1)

Simulasi dibangun di **Cisco Packet Tracer** menggunakan skema **Router-on-a-Stick** dengan 1 Router (**Cisco 2911 — `R1`**), 1 Managed Switch (**Cisco 2960-24TT — `SW1`**), 1 Server internal (**`Server-NexaTech`** di VLAN 40), dan 4 perangkat klien (`PC-Mgmt`, `PC-Dev`, `PC-NetIT`, `Laptop-Guest`).

![Topologi Logis NexaTech Solutions](assets/diagrams/topology-logical.jpg)

### Ringkasan Fitur yang Diimplementasikan

- **Segmentasi 5 VLAN (`/24`):** Management (10), Developer (20), Network & IT (30), Server (40), dan Guest (50).
- **Trunk 802.1Q & Inter-VLAN Routing:** Trunk pada `R1 G0/0` ↔ `SW1 Fa0/1` dengan subinterface `G0/0.10`–`G0/0.50` sebagai default gateway (`.1`).
- **DHCP Server di Router (`R1`):** Alokasi IP otomatis rentang `.100–.199` untuk VLAN 10, 20, 30, dan 50 dengan DNS mengarah ke `192.168.40.10`.
- **Layanan Internal (`Server-NexaTech` — `192.168.40.10`):** DNS & HTTP internal yang melayani domain `portal.nexatech.local`.
- **Isolasi Guest (`ACL_GUEST_IN`):** Extended ACL inbound pada `G0/0.50` yang mengizinkan DHCP dan DNS, lalu memblokir seluruh akses dari VLAN 50 ke VLAN internal (`192.168.10.0/24` – `192.168.40.0/24`).

---

## Dokumentasi & Bukti Pengujian

| Kategori              | File                                                                                 | Keterangan                                                      |
| :-------------------- | :----------------------------------------------------------------------------------- | :-------------------------------------------------------------- |
| Arsitektur & ACL      | [docs/architecture.md](docs/architecture.md)                                         | Daftar perangkat simulasi dan kebijakan akses antar-VLAN        |
| Rencana IP            | [network/addressing/ip-plan.md](network/addressing/ip-plan.md)                       | Tabel 5 VLAN, subnet `/24`, gateway, IP statis, & DHCP pool     |
| File Packet Tracer    | [network/topology/nexatech-lab.pkt](network/topology/nexatech-lab.pkt)               | File simulasi Cisco Packet Tracer                               |
| Config Router (`R1`)  | [network/configurations/r1-running-config.txt](network/configurations/r1-running-config.txt) | Running configuration Cisco 2911 (subinterface, DHCP, ACL)      |
| Config Switch (`SW1`) | [network/configurations/sw1-running-config.txt](network/configurations/sw1-running-config.txt) | Running configuration Cisco 2960 (trunk `Fa0/1`, access ports)  |
| Hasil Pengujian       | [tests/network-test-results.md](tests/network-test-results.md)                       | Tabel validasi 6 skenario pengujian (`T-01` – `T-06`, 100% PASS)|

### Bukti Screenshot Validasi

- **Routing & DNS (`T-03`, `T-04`):** [01-routing-dns-pass.png](assets/screenshots/01-routing-dns-pass.png)
- **Portal HTTP Internal (`T-05`):** [02-http-portal-pass.png](assets/screenshots/02-http-portal-pass.png)
- **Blokir Guest via ACL (`T-06`):** [03-acl-guest-denied.png](assets/screenshots/03-acl-guest-denied.png)

---

## Struktur Direktori

```text
nexatech-network-security-lab/
├── README.md
├── docs/
│   └── architecture.md                  # Arsitektur jaringan & matriks ACL
├── network/
│   ├── addressing/
│   │   └── ip-plan.md                   # Rencana IP 5 VLAN (/24)
│   ├── configurations/
│   │   ├── r1-running-config.txt        # Running-config Router R1
│   │   └── sw1-running-config.txt       # Running-config Switch SW1
│   └── topology/
│       └── nexatech-lab.pkt             # File simulasi Cisco Packet Tracer
├── tests/
│   └── network-test-results.md          # Hasil validasi T-01 s.d. T-06
├── assets/
│   ├── diagrams/
│   │   └── topology-logical.jpg         # Diagram topologi logis
│   └── screenshots/
│       ├── 01-routing-dns-pass.png
│       ├── 02-http-portal-pass.png
│       └── 03-acl-guest-denied.png
├── linux/                               # (Modul 2 - Direncanakan)
│   ├── administration/
│   └── hardening/
├── analysis/                            # (Modul 3 & 4 - Direncanakan)
│   ├── wireshark/
│   └── python/
└── reports/                             # Laporan akhir lab
```

---

## Cara Menjalankan Simulasi (Modul 1)

1. Buka file [network/topology/nexatech-lab.pkt](network/topology/nexatech-lab.pkt) menggunakan **Cisco Packet Tracer**.
2. Tunggu lampu link hijau (STP convergence selesai), lalu pastikan tiap PC klien telah menerima IP otomatis dari DHCP (`192.168.x.100`).
3. Uji konektivitas sesuai skenario pada [tests/network-test-results.md](tests/network-test-results.md):
   - Dari `PC-Mgmt`, jalankan `ping portal.nexatech.local` dan buka `http://portal.nexatech.local` di Web Browser.
   - Dari `Laptop-Guest`, jalankan `ping 192.168.40.10` dan `ping 192.168.10.100` untuk memverifikasi blokir `ACL_GUEST_IN`.
