# Arsitektur Jaringan & Aturan Akses — NexaTech Solutions

Dokumen ini menjelaskan perangkat simulasi dan kebijakan kontrol akses (*Access Control List* / ACL) untuk topologi **Router-on-a-Stick** pada **NexaTech Network & Security Lab (Lite Edition)** di Cisco Packet Tracer.

```text
                        [ R1 - Router ]
               (Subinterfaces G0/0.10 .. G0/0.50)
                               |
                         Trunk 802.1Q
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

## 1. Daftar Perangkat Simulasi

| Perangkat  | Tipe (Packet Tracer)  | VLAN        | Port / Interface             | Alamat IP                    | Peran                                    |
| :--------- | :-------------------- | :---------- | :--------------------------- | :--------------------------- | :--------------------------------------- |
| `R1`       | Router (2911 / 4321)  | 10–50       | `G0/0` (`G0/0.10`–`G0/0.50`) | `192.168.x.1/24`             | Inter-VLAN Routing, DHCP, & ACL          |
| `SW1`      | Managed Switch (2960) | 10 + Trunk  | `G0/1` (Trunk), `Fa0/1–24`   | `192.168.10.2/24` (SVI)      | Segmentasi 5 VLAN & trunk 802.1Q ke `R1` |
| `SRV-CORE` | Server-PT             | 40 (Server) | `Fa0/4` (Access)             | `192.168.40.10/24` (Statis)  | Server layanan internal (Web, DNS, DHCP) |
| `PC-MGT`   | PC-PT                 | 10 (Mgmt)   | `Fa0/1` (Access)             | DHCP (`192.168.10.100–.199`) | Workstation tim manajemen                |
| `PC-DEV`   | PC-PT                 | 20 (Dev)    | `Fa0/2` (Access)             | DHCP (`192.168.20.100–.199`) | Workstation tim developer                |
| `PC-NET`   | PC-PT                 | 30 (Net/IT) | `Fa0/3` (Access)             | DHCP (`192.168.30.100–.199`) | Workstation admin jaringan & IT          |
| `PC-GUEST` | PC-PT                 | 50 (Guest)  | `Fa0/5` (Access)             | DHCP (`192.168.50.100–.199`) | Perangkat tamu (akses terisolasi)        |

> Detail lengkap subnet, gateway, dan rentang IP dapat dilihat di [ip-plan.md](../network/addressing/ip-plan.md).

---

## 2. Aturan Akses Antar-VLAN (ACL Policy Matrix)

Aturan berikut diterapkan pada **Router (`R1`)** untuk membatasi komunikasi antar-VLAN sesuai prinsip *least privilege* (hak akses minimal):

| Sumber (Source)          | Tujuan (Destination)         | Aksi      | Layanan / Protokol        | Keterangan                                           |
| :----------------------- | :--------------------------- | :-------: | :------------------------ | :--------------------------------------------------- |
| **VLAN 30** (Network/IT) | Semua VLAN (`10–50`)         | **ALLOW** | Semua (SSH, ICMP, Web)    | Akses penuh untuk administrasi & troubleshooting     |
| **VLAN 10** (Management) | VLAN 40 (Server)             | **ALLOW** | HTTP, HTTPS, DNS, ICMP    | Mengakses layanan internal perusahaan                |
| **VLAN 10** (Management) | VLAN 20 (Developer)          | **DENY**  | Semua                     | Segmentasi antar-departemen                          |
| **VLAN 10** (Management) | VLAN 50 (Guest)              | **DENY**  | Semua                     | Mencegah interaksi dengan jaringan tamu              |
| **VLAN 20** (Developer)  | VLAN 40 (Server)             | **ALLOW** | HTTP, HTTPS, DNS, SSH     | Mengakses server aplikasi & layanan internal         |
| **VLAN 20** (Developer)  | VLAN 10 (Management)         | **DENY**  | Semua                     | Melindungi jaringan manajemen                        |
| **VLAN 20** (Developer)  | VLAN 50 (Guest)              | **DENY**  | Semua                     | Mencegah interaksi dengan jaringan tamu              |
| **VLAN 40** (Server)     | VLAN 10, 20, 30 (Internal)   | **ALLOW** | Balasan (*Established*)   | Merespons permintaan klien internal yang diizinkan   |
| **VLAN 40** (Server)     | VLAN 50 (Guest)              | **DENY**  | Semua                     | Server tidak boleh diakses atau menghubungi Guest    |
| **VLAN 50** (Guest)      | VLAN 10, 20, 30, 40          | **DENY**  | Semua (`192.168.10–40.x`) | **Isolasi Guest:** dilarang masuk jaringan internal  |
| **VLAN 50** (Guest)      | Eksternal / Internet         | **ALLOW** | HTTP, HTTPS, DNS          | Hanya boleh keluar ke jaringan publik (jika ada)     |

---

## Catatan Konsep Kunci

- **Inter-VLAN Routing:** Proses menghubungkan perangkat yang berbeda VLAN melalui router (secara bawaan, perangkat di VLAN berbeda tidak dapat saling berkomunikasi).
- **Router-on-a-Stick:** Teknik *inter-VLAN routing* yang hanya menggunakan 1 kabel fisik antara Switch dan Router. Satu port fisik router dipecah menjadi beberapa *subinterface* virtual (`G0/0.10`–`G0/0.50`) sebagai gateway masing-masing VLAN.
- **Trunk 802.1Q:** Konfigurasi khusus pada tautan Switch–Router agar 1 kabel fisik dapat membawa traffic dari banyak VLAN sekaligus dengan menempelkan tag (label) nomor VLAN pada setiap frame data.
- **ACL (Access Control List):** Daftar aturan *Allow* (izinkan) dan *Deny* (tolak) yang dipasang pada router untuk memfilter traffic antar-VLAN—misalnya memblokir VLAN 50 (Guest) agar tidak dapat masuk ke jaringan internal.
