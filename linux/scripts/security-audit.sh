#!/bin/bash
# NexaTech Linux Security Baseline Audit Script

echo "=========================================="
echo "   NEXATECH LINUX SECURITY AUDIT REPORT   "
echo "=========================================="
echo "Tanggal  : $(date)"
echo "Hostname : $(hostname)"
echo "OS       : $(lsb_release -ds)"
echo ""

echo "[1] Cek Izin Direktori RBAC (/opt/nexatech)"
ls -ld /opt/nexatech/*
echo ""

echo "[2] Status Layanan SSH & Konfigurasi Hardening"
systemctl is-active ssh
grep -E "^(PermitRootLogin|MaxAuthTries|AllowUsers)" /etc/ssh/sshd_config.d/99-nexatech-hardening.conf
echo ""

echo "[3] Status Firewall (UFW)"
sudo ufw status verbose
echo ""

echo "[4] Port Aktif (Listening TCP/UDP)"
sudo ss -tulnp | head -n 15
echo ""

echo "[5] Log Percobaan Login SSH Terakhir"
sudo journalctl -u ssh -n 5 --no-pager
echo "=========================================="
