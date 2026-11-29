#!/bin/bash
# NexaTech Linux Security Baseline Audit Script

echo "=========================================="
echo "   NEXATECH LINUX SECURITY AUDIT REPORT   "
echo "=========================================="
echo "Date     : $(date)"
echo "Hostname : $(hostname)"
echo "OS       : $(lsb_release -ds)"
echo ""

echo "[1] RBAC Directory Permissions Check (/opt/nexatech)"
ls -ld /opt/nexatech/*
echo ""

echo "[2] SSH Service Status & Hardening Configuration"
systemctl is-active ssh
grep -E "^(PermitRootLogin|MaxAuthTries|AllowUsers)" /etc/ssh/sshd_config.d/99-nexatech-hardening.conf
echo ""

echo "[3] Firewall Status (UFW)"
sudo ufw status verbose
echo ""

echo "[4] Active Listening Ports (TCP/UDP)"
sudo ss -tulnp | head -n 15
echo ""

echo "[5] Recent SSH Login Attempt Logs"
sudo journalctl -u ssh -n 5 --no-pager
echo "=========================================="
