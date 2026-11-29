# Linux Administration & Security Hardening Results

Pengujian dilakukan pada sistem Ubuntu 24.04.5 LTS dengan fokus pada penerapan *Least Privilege* (RBAC), *SSH Hardening*, dan pengamanan *Host Firewall* (UFW).

| Test ID | Skenario Pengujian | Perintah / Metode Uji | Hasil yang Diharapkan | Hasil Aktual | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **L-01** | Isolasi Direktori RBAC (Allow) | `sudo -u budi_dev touch /opt/nexatech/dev-app/app.txt` | User `budi_dev` dapat membuat & membaca file di folder `nexa_dev` | File `app.txt` berhasil dibuat dan ditampilkan | **PASS** |
| **L-02** | Isolasi Direktori RBAC (Deny) | `sudo -u budi_dev ls /opt/nexatech/net-configs` | Akses ke folder departemen lain (`nexa_netit`) ditolak | Muncul pesan `Permission denied` (`chmod 770` bekerja) | **PASS** |
| **L-03** | Validasi & Aktivasi SSH Hardening | `sudo sshd -t && systemctl status ssh` | Sintaks valid, `PermitRootLogin no`, `AllowUsers` aktif, layanan berjalan | `sshd -t` tanpa error, `ssh.service` berstatus `active (running)` | **PASS** |
| **L-04** | Kebijakan Firewall & Anti Brute-Force | `sudo ufw status verbose` | Default `deny incoming`, `22/tcp LIMIT IN`, `80/tcp ALLOW IN` | Seluruh aturan aktif sesuai kebijakan *least privilege* | **PASS** |
| **L-05** | Skrip Audit Keamanan Otomatis | `./linux/scripts/security-audit.sh` | Menampilkan ringkasan RBAC, SSH, UFW, port aktif, dan log SSH | Seluruh 5 bagian laporan audit tampil tanpa error | **PASS** |
