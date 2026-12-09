#!/usr/bin/env bash
# Prints everything you need for screenshots. Usage: sudo bash scripts/verify.sh
echo "=== Server IP ==="; ip -4 a | grep inet
echo; echo "=== Asterisk version ==="; asterisk -rx 'core show version'
echo; echo "=== PJSIP endpoints ==="; asterisk -rx 'pjsip show endpoints'
echo; echo "=== PJSIP transports ==="; asterisk -rx 'pjsip show transports'
echo; echo "=== Registered contacts ==="; asterisk -rx 'pjsip show contacts'
echo; echo "=== Dialplan (internal) ==="; asterisk -rx 'dialplan show internal'
echo; echo "=== SIP port listening ==="; ss -lunp | grep 5060
echo; echo "=== Recordings ==="; ls -l /var/spool/asterisk/monitor/
