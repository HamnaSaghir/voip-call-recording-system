#!/usr/bin/env bash
# Installs Asterisk on Kali/Debian/Ubuntu and deploys the configs in ../config
# Usage: sudo bash scripts/install.sh
set -e

if [ "$EUID" -ne 0 ]; then
  echo "Please run with sudo: sudo bash scripts/install.sh"
  exit 1
fi

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"

echo "[1/5] Installing Asterisk..."
apt update
command -v asterisk >/dev/null || apt install -y asterisk
systemctl enable --now asterisk

echo "[2/5] Backing up and deploying configs..."
for f in pjsip.conf extensions.conf; do
  if [ -f "/etc/asterisk/$f" ] && [ ! -f "/etc/asterisk/$f.bak" ]; then
    cp "/etc/asterisk/$f" "/etc/asterisk/$f.bak"
  fi
  cp "$REPO_DIR/config/$f" "/etc/asterisk/$f"
  chown asterisk:asterisk "/etc/asterisk/$f"
  chmod 640 "/etc/asterisk/$f"
done

echo "[3/5] Preparing recording folder..."
mkdir -p /var/spool/asterisk/monitor
chown -R asterisk:asterisk /var/spool/asterisk/monitor
chmod -R 755 /var/spool/asterisk/monitor

echo "[4/5] Reloading Asterisk..."
systemctl restart asterisk
sleep 3
asterisk -rx 'pjsip reload' || true
asterisk -rx 'dialplan reload' || true

echo "[5/5] Done. Run: sudo bash scripts/verify.sh"
