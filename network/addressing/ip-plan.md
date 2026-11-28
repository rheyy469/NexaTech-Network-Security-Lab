# Rencana Pengalamatan IP (IP Addressing Plan) — NexaTech Solutions

Dokumen ini berisi rencana segmentasi jaringan menggunakan **5 VLAN** untuk lab simulasi **NexaTech Network & Security Lab (Lite Edition)** di Cisco Packet Tracer.

---

## 1. Tabel Alokasi VLAN & Subnet

Semua VLAN menggunakan prefix **`/24`** (Subnet Mask `255.255.255.0`), yang menyediakan **254 alamat host** yang dapat digunakan (`.1` hingga `.254`) per VLAN.

| VLAN | Nama VLAN    | Subnet            | Gateway        | IP Statis (`.2–.49`)        | DHCP Pool (`.100–.199`)       | Keterangan                      |
| :--: | :----------- | :---------------- | :------------- | :-------------------------- | :---------------------------- | :------------------------------ |
|  10  | Management   | `192.168.10.0/24` | `192.168.10.1` | `192.168.10.2 – .49`        | `192.168.10.100 – .199`       | Manajemen & SVI Switch          |
|  20  | Developer    | `192.168.20.0/24` | `192.168.20.1` | `192.168.20.2 – .49`        | `192.168.20.100 – .199`       | Tim pengembang & workstation    |
|  30  | Network & IT | `192.168.30.0/24` | `192.168.30.1` | `192.168.30.2 – .49`        | `192.168.30.100 – .199`       | Admin jaringan & IT support     |
|  40  | Server       | `192.168.40.0/24` | `192.168.40.1` | `192.168.40.2 – .49`        | *Tidak dipakai (Statis)*      | Server internal (Web/DNS/DHCP)  |
|  50  | Guest        | `192.168.50.0/24` | `192.168.50.1` | *Tidak dipakai (DHCP)*      | `192.168.50.100 – .199`       | Akses tamu (terisolasi)         |

> **Catatan:** Subnet Mask semua VLAN adalah `255.255.255.0` dan Broadcast Address masing-masing adalah `192.168.<VLAN>.255`.

---

## 2. Konvensi Rentang Alamat Host per Subnet (`/24`)

| Oktet Terakhir  | Kategori   | Penggunaan                                             |
| :-------------- | :--------- | :----------------------------------------------------- |
| `.0`            | Network ID | Identitas jaringan (tidak dapat dipakai host)          |
| `.1`            | Gateway    | Subinterface Router (`G0/0.<VLAN>`)                    |
| `.2` – `.49`    | IP Statis  | Switch management, Server, dan perangkat infrastruktur |
| `.50` – `.99`   | Reserved   | Cadangan untuk ekspansi IP statis                      |
| `.100` – `.199` | DHCP Pool  | Alokasi otomatis untuk PC karyawan dan perangkat tamu  |
| `.200` – `.254` | Reserved   | Cadangan untuk kebutuhan khusus di masa depan          |
| `.255`          | Broadcast  | Alamat broadcast jaringan (tidak dapat dipakai host)   |

---

## 3. Contoh Alokasi IP Statis Perangkat Inti

| Perangkat  | Interface / SVI | VLAN | Alamat IP       | Subnet Mask     | Gateway        | Peran                   |
| :--------- | :-------------- | :--: | :-------------- | :-------------- | :------------- | :---------------------- |
| `R1`       | `G0/0.10`       |  10  | `192.168.10.1`  | `255.255.255.0` | —              | Gateway VLAN 10         |
| `R1`       | `G0/0.20`       |  20  | `192.168.20.1`  | `255.255.255.0` | —              | Gateway VLAN 20         |
| `R1`       | `G0/0.30`       |  30  | `192.168.30.1`  | `255.255.255.0` | —              | Gateway VLAN 30         |
| `R1`       | `G0/0.40`       |  40  | `192.168.40.1`  | `255.255.255.0` | —              | Gateway VLAN 40         |
| `R1`       | `G0/0.50`       |  50  | `192.168.50.1`  | `255.255.255.0` | —              | Gateway VLAN 50         |
| `SW1`      | `Vlan10` (SVI)  |  10  | `192.168.10.2`  | `255.255.255.0` | `192.168.10.1` | Manajemen Switch        |
| `SRV-CORE` | `FastEthernet0` |  40  | `192.168.40.10` | `255.255.255.0` | `192.168.40.1` | Server Web / DNS / DHCP |

---

## 4. Ringkasan Konsep Dasar

- **VLAN (Virtual LAN):** Membagi 1 switch fisik menjadi beberapa jaringan terpisah secara logis—ibarat membagi satu gedung kantor menjadi 5 ruangan terkunci agar tamu tidak bisa masuk ke ruang server.
- **Subnet & `/24`:** Blok alamat IP untuk tiap jaringan. Prefix `/24` (`255.255.255.0`) menyediakan 254 alamat IP yang dapat dipakai perangkat (`.1` hingga `.254`).
- **Gateway:** "Pintu keluar" di tiap VLAN agar perangkat dapat berkomunikasi ke VLAN lain. Di project ini, gateway selalu memakai alamat `.1` (misal `192.168.10.1`).
- **DHCP vs IP Statis:** **DHCP** memberi alamat IP otomatis ke komputer karyawan/tamu (`.100`–`.199`). **IP Statis** diisi manual agar alamatnya tetap—wajib untuk server dan perangkat jaringan (`.2`–`.49`).
