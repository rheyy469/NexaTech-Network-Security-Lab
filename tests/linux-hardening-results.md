# Linux Administration & Security Hardening Results

Testing was performed on Ubuntu 24.04.5 LTS with a focus on enforcing *Least Privilege* (RBAC), *SSH Hardening*, and *Host Firewall* (UFW) protection.

| Test ID | Test Scenario | Command / Test Method | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **L-01** | RBAC Directory Isolation (Allow) | `sudo -u budi_dev touch /opt/nexatech/dev-app/app.txt` | User `budi_dev` can create and read files in the `nexa_dev` directory | File `app.txt` was successfully created and listed | **PASS** |
| **L-02** | RBAC Directory Isolation (Deny) | `sudo -u budi_dev ls /opt/nexatech/net-configs` | Access to another department's directory (`nexa_netit`) is denied | Returned `Permission denied` (`chmod 770` enforced) | **PASS** |
| **L-03** | SSH Hardening Validation & Activation | `sudo sshd -t && systemctl status ssh` | Valid syntax, `PermitRootLogin no`, `AllowUsers` active, service running | `sshd -t` passed with no errors; `ssh.service` is `active (running)` | **PASS** |
| **L-04** | Firewall Policy & Anti Brute-Force | `sudo ufw status verbose` | Default `deny incoming`, `22/tcp LIMIT IN`, `80/tcp ALLOW IN` | All rules active in accordance with *least privilege* policy | **PASS** |
| **L-05** | Automated Security Audit Script | `./linux/scripts/security-audit.sh` | Displays summary of RBAC, SSH, UFW, listening ports, and SSH logs | All 5 sections of the audit report displayed without errors | **PASS** |
